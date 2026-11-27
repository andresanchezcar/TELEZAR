import os

from flask import Flask, render_template, request

from config import Config
from app.extensions import csrf, db, login_manager


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    uri = app.config.get("SQLALCHEMY_DATABASE_URI", "")
    if uri.startswith("sqlite:///"):
        db_dir = os.path.dirname(uri[len("sqlite:///"):])
        if db_dir:
            os.makedirs(db_dir, exist_ok=True)

    from flask import send_from_directory

    @app.route("/uploads/<path:filename>")
    def uploaded_file(filename):
        return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

    from app.blueprints.admin import admin_bp
    from app.blueprints.auth import auth_bp
    from app.blueprints.public import public_bp

    app.register_blueprint(public_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    init_database(app)

    register_error_handlers(app)
    register_template_helpers(app)
    register_security(app)

    return app


def init_database(app):
    """Crea las tablas faltantes y agrega columnas nuevas (migracion aditiva segura)."""
    from sqlalchemy import inspect, text

    with app.app_context():
        db.create_all()

        inspector = inspect(db.engine)
        existing_tables = set(inspector.get_table_names())
        for table in db.metadata.sorted_tables:
            if table.name not in existing_tables:
                continue
            existing_cols = {c["name"] for c in inspector.get_columns(table.name)}
            for column in table.columns:
                if column.name in existing_cols or column.primary_key:
                    continue
                col_type = column.type.compile(dialect=db.engine.dialect)
                ddl = f'ALTER TABLE "{table.name}" ADD COLUMN "{column.name}" {col_type}'
                default = getattr(column, "default", None)
                if default is not None and getattr(default, "is_scalar", False):
                    arg = default.arg
                    if isinstance(arg, bool):
                        ddl += f" DEFAULT {1 if arg else 0}"
                    elif isinstance(arg, (int, float)):
                        ddl += f" DEFAULT {arg}"
                    elif isinstance(arg, str):
                        ddl += " DEFAULT '" + arg.replace("'", "''") + "'"
                db.session.execute(text(ddl))
        db.session.commit()

        _backfill_user_roles()
        ensure_settings()


def ensure_settings():
    """Agrega ajustes nuevos y migra los antiguos a su version multiple.

    Es idempotente: conserva los valores ya guardados y solo crea las claves
    que falten, de modo que al desplegar nuevas versiones del sitio los
    ajustes aparezcan en el panel sin tener que editar la base de datos.
    """
    import json

    from app.models import Setting
    from app.settings_spec import LEGACY_SETTINGS, SETTINGS

    rows = {s.key: s for s in Setting.query.all()}
    spec = {key: (label, section, ftype) for key, label, section, ftype, _ in SETTINGS}
    changed = False

    # Migra los ajustes antiguos de una sola imagen al nuevo campo multiple.
    for old, new in LEGACY_SETTINGS.items():
        old_row = rows.get(old)
        if old_row is None:
            continue
        new_row = rows.get(new)
        if new_row is None and new in spec:
            label, section, ftype = spec[new]
            old_value = (old_row.value or "").strip()
            value = json.dumps([old_value], ensure_ascii=False) if old_value else ""
            new_row = Setting(
                key=new, label=label, section=section, field_type=ftype, value=value
            )
            db.session.add(new_row)
            rows[new] = new_row
        elif new_row is not None and not (new_row.value or "").strip():
            old_value = (old_row.value or "").strip()
            if old_value:
                new_row.value = json.dumps([old_value], ensure_ascii=False)
        db.session.delete(old_row)
        rows.pop(old, None)
        changed = True

    for key, label, section, ftype, value in SETTINGS:
        row = rows.get(key)
        if row is not None and not isinstance(row, bool):
            if row.field_type != ftype or row.label != label or row.section != section:
                row.field_type = ftype
                row.label = label
                row.section = section
                changed = True
            if ftype == "images" and row.value:
                val = (row.value or "").strip()
                if val and not (val.startswith("[") and val.endswith("]")):
                    row.value = json.dumps([val], ensure_ascii=False)
                    changed = True
            continue
        db.session.add(
            Setting(key=key, label=label, section=section, field_type=ftype, value=value)
        )
        rows[key] = True
        changed = True

    if changed:
        db.session.commit()


def _backfill_user_roles():
    """Garantiza que los usuarios tengan rol: el mas antiguo es Super Admin."""
    if "users" not in db.metadata.tables:
        return
    from app.models import User

    users = User.query.order_by(User.id).all()
    if not users:
        return
    changed = False
    for user in users:
        if not user.role:
            user.role = "admin"
            changed = True
    if not any(u.role == "superadmin" for u in users):
        users[0].role = "superadmin"
        changed = True
    if changed:
        db.session.commit()


def register_security(app):
    """Cookies seguras y cabeceras de seguridad (sin romper el sitio)."""
    forced_secure = os.environ.get("SESSION_COOKIE_SECURE")

    @app.before_request
    def _secure_cookies():
        if forced_secure is not None:
            app.config["SESSION_COOKIE_SECURE"] = forced_secure == "1"
        else:
            proto = request.headers.get("X-Forwarded-Proto") or request.environ.get(
                "wsgi.url_scheme", ""
            )
            app.config["SESSION_COOKIE_SECURE"] = proto == "https"

    @app.after_request
    def _security_headers(resp):
        resp.headers.setdefault("X-Content-Type-Options", "nosniff")
        resp.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        resp.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        resp.headers.setdefault(
            "Permissions-Policy", "geolocation=(), microphone=(), camera=()"
        )
        resp.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; "
            "img-src 'self' data: https:; "
            "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com; "
            "script-src 'self'; "
            "object-src 'none'; "
            "frame-ancestors 'self'; "
            "base-uri 'self'; "
            "form-action 'self'",
        )
        if request.is_secure or request.headers.get("X-Forwarded-Proto") == "https":
            resp.headers.setdefault(
                "Strict-Transport-Security", "max-age=31536000; includeSubDomains"
            )
        return resp


def register_error_handlers(app):
    @app.errorhandler(403)
    def forbidden(e):
        return render_template("403.html"), 403

    @app.errorhandler(404)
    def not_found(e):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        db.session.rollback()
        return render_template("500.html"), 500


def register_template_helpers(app):
    from datetime import datetime

    from app.chart import line_chart_svg
    from app.chart3d import attenuation_data_uri, distance_data_uri
    from app.utils import base_context

    app.jinja_env.globals["line_chart"] = line_chart_svg
    app.jinja_env.globals["distance_chart_3d"] = distance_data_uri
    app.jinja_env.globals["attenuation_chart_3d"] = attenuation_data_uri

    @app.context_processor
    def inject_globals():
        ctx = base_context()
        ctx["current_year"] = datetime.utcnow().year
        return ctx

    @app.template_filter("json_list")
    def json_list(value):
        """Convierte un valor JSON (lista) guardado en un ajuste en una lista."""
        import json

        if not value:
            return []
        if isinstance(value, (list, tuple)):
            return list(value)
        val = str(value).strip()
        try:
            data = json.loads(val)
            if isinstance(data, list):
                return data
            if isinstance(data, str) and data:
                return [data]
        except (ValueError, TypeError):
            pass
        if val.startswith("/") or val.startswith("http"):
            return [val]
        return []

    @app.template_filter("money")
    def money(value):
        if value is None:
            return "Consultar"
        return "${:,.0f}".format(float(value)).replace(",", ".")

    @app.template_filter("date_es")
    def date_es(value):
        if not value:
            return ""
        meses = [
            "enero", "febrero", "marzo", "abril", "mayo", "junio",
            "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
        ]
        try:
            return f"{value.day} de {meses[value.month - 1]} de {value.year}"
        except (AttributeError, ValueError, IndexError):
            return str(value)
