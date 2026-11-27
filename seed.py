"""
Crea la base de datos y llena el contenido inicial del sitio.

Uso:
    python seed.py          # crea tablas y siembra contenido de ejemplo
"""

import os
from datetime import date

from sqlalchemy import text

from app import create_app
from app.extensions import db
from app.models import (
    Brand,
    Category,
    Certificate,
    CertificateTest,
    GalleryImage,
    Page,
    Product,
    Service,
    Setting,
    User,
    new_cert_code,
    unique_slug,
)
from app.settings_spec import SETTINGS

app = create_app()

PAGES = [
    {
        "slug": "nosotros",
        "title": "Nosotros",
        "subtitle": "Deseamos que sepas quienes somos, porque lo hacemos y para quien lo hacemos",
        "show_in_nav": True,
        "order": 1,
        "body": """
<h2>Objetivos</h2>
<p><strong>Generales:</strong> Ser lideres en la prestacion de servicios de mantenimiento preventivo, correctivo, reparacion, calibracion y ajuste mecanico de los diferentes equipos de fibra optica.</p>
<h3>Especificos</h3>
<ul>
<li>Alcanzar un crecimiento empresarial en la prestacion del servicio para posicionarnos en el area de redes, camaras de vigilancia, seguridad y telecomunicaciones, innovando con la tecnologia actual.</li>
<li>Contar con los mejores equipos, instrumentos de medicion y maquinaria de fibra optica.</li>
<li>Disponer del mejor portafolio de servicios de telecomunicaciones para garantizar a nuestros clientes seguridad y tranquilidad al escogernos.</li>
<li>Lograr un posicionamiento de marca empresarial para ser reconocidos esencialmente por nuestros clientes.</li>
</ul>
<h2>Mision</h2>
<p>Generar y fomentar soluciones que satisfagan las necesidades de nuestros clientes en el area de redes y telecomunicaciones, comprometiendonos con puntualidad, compromiso, eficiencia, eficacia y actitud positiva de parte de nuestros empleados.</p>
<h2>Vision</h2>
<p>Ser una empresa lider en la prestacion de instalacion, mantenimiento, soporte tecnico, certificacion, calibracion y reparacion de maquinas de empalme, cortadoras, pinzas de trafico, OPM, VFL, OTDR y todo en cuanto al servicio de laboratorio en equipos de telecomunicaciones.</p>
<h2>Compromiso empresarial</h2>
<p>En concordancia con su mision, TELEZAR COMUNICACIONES se compromete a prestar un servicio en las areas de redes y telecomunicaciones de optima calidad, soportado en la implementacion, mantenimiento y mejoramiento continuo y con la participacion activa de personal calificado.</p>
<h2>Lineamientos generales</h2>
<ul>
<li>Aumentar la satisfaccion de nuestros clientes.</li>
<li>Mantener un excelente ambiente laboral y operativo.</li>
<li>Mejorar constantemente el ambito financiero para garantizar la sostenibilidad y el crecimiento de nuestra empresa.</li>
</ul>
""",
    },
    {
        "slug": "capacitaciones",
        "title": "Capacitaciones y entrenamiento",
        "subtitle": "Formacion practica para el trabajo con fibra optica",
        "show_in_nav": True,
        "order": 3,
        "body": """
<p>En TELEZAR COMUNICACIONES contamos con el equipo humano que le ensena, capacita y guia en el arduo pero hermoso trabajo de redes y fibra optica.</p>
<h3>Entrenamiento practico</h3>
<p>Capacitaciones basadas en un 90% de practica, dirigidas a estudiantes, docentes, tecnicos y operarios de equipos de fibra optica, con el proposito de que desarrollen destrezas en el manejo de instrumentos y la elaboracion de proyectos para la instalacion e implementacion de fibra optica.</p>
<h3>Que aprenderas</h3>
<ul>
<li>Empalmaria por fusion y conectorizacion.</li>
<li>Preparacion de cajas de empalme, ODF, bandejas de terminacion y sangrias.</li>
<li>Enrutamiento y aprovisionamiento de redes de fibra optica.</li>
<li>Uso de unidades opticas, cortadoras de precision, OTDR y medidores de potencia.</li>
<li>Tendido de fibra optica subterranea, aerea autosoportada (ADSS), interior y exterior.</li>
</ul>
<p>Tenemos el equipo tecnico y humano que cuenta con la experiencia y experticia para que aprendas a usar unidades opticas, cortadoras de precision y muchos mas.</p>
""",
    },
    {
        "slug": "soporte",
        "title": "Centro de Soporte Tecnico (CST)",
        "subtitle": "Reparacion y mantenimiento de sus equipos de fibra optica",
        "show_in_nav": True,
        "order": 4,
        "body": """
<p>En nuestro Centro de Soporte Tecnico reparamos y mantenemos fusionadoras, OTDR, cortadoras, identificadores de trafico, OPM y otros equipos de fibra optica de cualquier tipo y marca.</p>
<h3>Nuestros servicios del CST</h3>
<ul>
<li>Cambio de electrodos.</li>
<li>Ajuste de unidad optica.</li>
<li>Ajuste de motores.</li>
<li>Ajuste de unidad de alineacion.</li>
<li>Ajuste de unidad de horno.</li>
<li>Ajuste de cortadora de precision.</li>
<li>Reemplazo de piezas desgastadas o rotas.</li>
<li>Verificacion de funcionamiento de baterias y cargadores.</li>
<li>Actualizacion de firmware.</li>
<li>Limpieza general de empalmadoras y de precision.</li>
<li>Limpieza de maletin de transporte.</li>
</ul>
<blockquote>Los instrumentos comprobados y calibrados periodicamente son esenciales para garantizar el correcto funcionamiento de su equipo.</blockquote>
""",
    },
]

SERVICES = [
    {
        "title": "Instalacion y empalmaria de fibra optica",
        "icon": "fiber",
        "featured": True,
        "order": 1,
        "excerpt": "Empalmaria por fusion, conectorizacion, preparacion de cajas de empalme, ODF, bandejas de terminacion, sangrias y enrutamientos.",
        "body": "Servicio tecnico en aprovisionamiento, alistamiento y mantenimiento de redes de fibra optica, incluye empalmaria por fusion, conectorizacion, preparacion de cajas de empalme, ODF, bandejas de terminacion, sangrias y enrutamientos.",
    },
    {
        "title": "Tendido de fibra optica",
        "icon": "network",
        "featured": False,
        "order": 2,
        "excerpt": "Tendido de fibra optica en areas subterraneas canalizadas, aereas autosoportadas (ADSS), interior y exterior.",
        "body": "Tendido de fibra optica en areas subterraneas a traves de canalizaciones, areas aereas autosoportadas (ADSS) e instalaciones interior/exterior, cumpliendo las normas del sector.",
    },
    {
        "title": "Certificacion y pruebas con OTDR",
        "icon": "cert",
        "featured": True,
        "order": 3,
        "excerpt": "Certificacion y pruebas de enlaces opticos con OTDR y medidores de potencia para la entrega a satisfaccion de los proyectos.",
        "body": "Certificacion y pruebas de enlaces opticos con instrumentos como OTDR (Optical Time Domain Reflectometer), revision de enlaces de fibra optica y entrega de resultados para la certificacion de los proyectos ejecutados.",
    },
    {
        "title": "Cuadrillas moviles 24/7",
        "icon": "support",
        "featured": False,
        "order": 4,
        "excerpt": "Suministro de cuadrillas moviles equipadas para empalmaria, tendido y obras civiles, por proyectos, horas, dias o meses.",
        "body": "Suministro de cuadrillas moviles equipadas y acondicionadas para trabajos de empalmaria, tendido y obras civiles, por proyectos, horas, dias o meses, segun la necesidad del cliente, con disponibilidad las 24 horas y los fines de semana.",
    },
    {
        "title": "Reparacion y mantenimiento de equipos",
        "icon": "tools",
        "featured": True,
        "order": 5,
        "excerpt": "Reparacion y mantenimiento de fusionadoras, OTDR, cortadoras, identificadores de trafico, OPM y otros equipos de fibra optica.",
        "body": "Reparacion y mantenimiento de fusionadoras, OTDR, cortadoras, identificadores de trafico, OPM y otros equipos de fibra optica de cualquier tipo y marca, en nuestro Centro de Soporte Tecnico.",
    },
    {
        "title": "Capacitacion y entrenamiento",
        "icon": "train",
        "featured": False,
        "order": 6,
        "excerpt": "Capacitaciones 90% practicas para estudiantes, docentes, tecnicos y operarios de equipos de fibra optica.",
        "body": "Capacitacion basada en un 90% de practica dirigida a estudiantes, docentes, tecnicos y operarios de equipos de fibra optica, con el proposito de que desarrollen destrezas en el manejo de instrumentos y la elaboracion de proyectos de instalacion e implementacion de fibra optica.",
    },
]

CATEGORIES = [
    ("Equipos de medicion y empalme", 1),
    ("Herramientas", 2),
    ("Insumos y repuestos", 3),
]

PRODUCTS = [
    {
        "name": "OTDR: reflectometro de dominio de tiempo optico",
        "category": "Equipos de medicion y empalme",
        "availability": "ambos",
        "price": None,
        "featured": True,
        "summary": "Reflectometro optico para certificacion y revision de enlaces de fibra optica.",
        "description": "Equipo profesional para medicion y certificacion de enlaces de fibra optica. Ideal para contratistas, instaladores y empresas de telecomunicaciones. Incluye cargador, maletin de transporte y accesorios.",
    },
    {
        "name": "Fusionadora de fibra optica",
        "category": "Equipos de medicion y empalme",
        "availability": "ambos",
        "price": None,
        "featured": True,
        "summary": "Fusionadora para empalme de fibra optica de todas las marcas.",
        "description": "Maquina de empalme por fusion para redes de fibra optica. Antes de la entrega se verifica su alineacion, unidad optica, horno y firmaware.",
    },
    {
        "name": "Electrodos para fusionadora (todas las marcas)",
        "category": "Insumos y repuestos",
        "availability": "venta",
        "price": 180000,
        "featured": False,
        "summary": "Electrodos de alta calidad compatibles con las principales marcas de fusionadoras.",
        "description": "Paquete de electrodos para fusionadoras de fibra optica. Compatibles con Fujikura, Fitel, Sumitomo, Innova, Signal y mas. Garantia de calidad y duracion.",
    },
    {
        "name": "Alicates pelacables de fibra optica / Stripper",
        "category": "Herramientas",
        "availability": "venta",
        "price": 85000,
        "featured": False,
        "summary": "Pinza pelacables de precision para recubrimientos de fibra optica.",
        "description": "Alicate stripper de precision para retirar el recubrimiento primario de la fibra optica sin danar el nucleo. Imprescindible para empalmaria y conectorizacion.",
    },
    {
        "name": "Medidor de potencia optica (OPM)",
        "category": "Equipos de medicion y empalme",
        "availability": "ambos",
        "price": None,
        "featured": False,
        "summary": "Medidor de potencia optica para verificacion de niveles de senal.",
        "description": "Medidor OPM para verificar la potencia de los enlaces de fibra optica. Calibrado y verificado en nuestro laboratorio.",
    },
    {
        "name": "Cortadora de precision (cleaver)",
        "category": "Herramientas",
        "availability": "ambos",
        "price": None,
        "featured": False,
        "summary": "Cortadora de precision para corte limpio de fibra optica.",
        "description": "Cortadora cleaver de precision que garantiza angulos de corte optimos para empalmes de baja perdida.",
    },
    {
        "name": "Cajas de empalme, ODF y bandejas",
        "category": "Insumos y repuestos",
        "availability": "venta",
        "price": None,
        "featured": False,
        "summary": "Bandejas de terminacion y organizacion para redes de fibra optica.",
        "description": "Cajas de empalme, ODF y bandejas de terminacion para la organizacion y proteccion de empalmes en redes de fibra optica.",
    },
    {
        "name": "Pinza identificadora de trafico (VFL)",
        "category": "Equipos de medicion y empalme",
        "availability": "ambos",
        "price": None,
        "featured": False,
        "summary": "Identificador de trafico y localizador visual de fallas.",
        "description": "Pinza identificadora de trafico y localizador visual de fallas (VFL) para verificar continuidad e identificar hilos en redes de fibra optica.",
    },
]

BRANDS = [
    "DVP", "Fitel", "Fujikura", "Iino", "KOM", "Multicom",
    "Promax", "Signal", "Sky", "Sumitomo", "Telecom",
]

CERTIFICATES = [
    {
        "serial": "27AM1701",
        "cert_type": "calibracion",
        "device_type": "opm",
        "doc_mode": "generar",
        "client": "Empresa de telecomunicaciones",
        "client_doc": "900123456-7",
        "client_email": "cliente@ejemplo.com",
        "equipment": "Fusionadora de fibra optica",
        "equipment_brand": "Fujikura",
        "equipment_model": "FSM-80S",
        "uncertainty": "0.05",
        "std_wavelength": "1310 / 1550",
        "issued_date": date(2024, 11, 20),
        "next_date": date(2027, 11, 20),
        "test_equipment": "Medidor de potencia optica patron EXFO FPM-600 (serie EX12345)",
        "certifier": "Ing. Andres Sanchez",
        "certifier_role": "Director tecnico",
        "notes": "Certificacion de calibracion y ajuste de unidad optica.",
        "tests": [
            ("1", "1310.00", "-3.25", "1310.01", True),
            ("2", "1550.00", "-4.10", "1549.99", True),
            ("3", "1625.00", "-6.30", "1625.02", True),
        ],
    },
    {
        "serial": "TZC0738",
        "cert_type": "calibracion",
        "device_type": "opm",
        "doc_mode": "generar",
        "client": "Contratista de redes",
        "client_doc": "10203040",
        "client_email": "contacto@ejemplo.com",
        "equipment": "Medidor de potencia optica",
        "equipment_brand": "JDSU",
        "equipment_model": "OLP-35",
        "uncertainty": "0.05",
        "std_wavelength": "1310 / 1550",
        "issued_date": date(2024, 10, 2),
        "next_date": date(2027, 10, 2),
        "test_equipment": "Fuente laser patron JDSU OLS-35 (serie JD9988)",
        "certifier": "Ing. Andres Sanchez",
        "certifier_role": "Director tecnico",
        "notes": "Verificacion de calibracion de reflectometro OTDR.",
        "tests": [
            ("1", "1310.00", "-2.80", "1310.00", True),
            ("2", "1550.00", "-3.40", "1550.01", True),
        ],
    },
]


def seed():
    with app.app_context():
        from sqlalchemy import inspect

        inspector = inspect(db.engine)
        tables = set(inspector.get_table_names())

        # --- Tablas -----------------------------------------------------
        if not tables:
            db.create_all()
            print("* Tablas creadas en la base de datos.")
        else:
            db.create_all()
            print("* Tablas verificadas.")

        # --- Administrador ---------------------------------------------
        if User.query.count() == 0:
            username = os.environ.get("ADMIN_USERNAME", "admin")
            password = os.environ.get("ADMIN_PASSWORD", "admin123")
            email = os.environ.get("ADMIN_EMAIL", "admin@telezarcomunicaciones.com")
            admin = User(username=username, email=email, role="superadmin")
            admin.set_password(password)
            admin.full_name = "Administrador Telezar"
            db.session.add(admin)
            print(f"* Usuario administrador creado: {username} / {password}")
        else:
            print("* Usuarios ya existentes.")

        # --- Ajustes ----------------------------------------------------
        existing_keys = {s.key for s in Setting.query.all()}
        added = 0
        for key, label, section, ftype, value in SETTINGS:
            if key in existing_keys:
                continue
            db.session.add(Setting(
                key=key, label=label, section=section, field_type=ftype, value=value,
            ))
            added += 1
        if added:
            print(f"* {added} ajustes nuevos agregados.")
        else:
            print("* Ajustes ya existentes.")

        # --- Paginas ----------------------------------------------------
        if Page.query.count() == 0:
            for p in PAGES:
                db.session.add(Page(
                    slug=p["slug"],
                    title=p["title"],
                    subtitle=p["subtitle"],
                    body=p["body"],
                    show_in_nav=p["show_in_nav"],
                    order=p["order"],
                ))
            print(f"* {len(PAGES)} paginas creadas.")
        else:
            print("* Paginas ya existentes.")

        # --- Servicios --------------------------------------------------
        if Service.query.count() == 0:
            for s in SERVICES:
                db.session.add(Service(
                    title=s["title"],
                    slug=unique_slug(Service, s["title"]),
                    icon=s["icon"],
                    excerpt=s["excerpt"],
                    body=s["body"],
                    featured=s["featured"],
                    order=s["order"],
                ))
            print(f"* {len(SERVICES)} servicios creados.")
        else:
            print("* Servicios ya existentes.")

        # --- Categorias y productos -------------------------------------
        if Category.query.count() == 0:
            cats = {}
            for name, order in CATEGORIES:
                cat = Category(name=name, slug=unique_slug(Category, name), order=order)
                cats[name] = cat
                db.session.add(cat)
            print(f"* {len(CATEGORIES)} categorias creadas.")

            if Product.query.count() == 0:
                for p in PRODUCTS:
                    db.session.add(Product(
                        name=p["name"],
                        slug=unique_slug(Product, p["name"]),
                        summary=p["summary"],
                        description=p["description"],
                        price=p["price"],
                        category=cats[p["category"]],
                        availability=p["availability"],
                        featured=p["featured"],
                    ))
                print(f"* {len(PRODUCTS)} productos creados.")
        else:
            print("* Categorias/proyectos ya existentes.")

        # --- Marcas -------------------------------------------------------
        if Brand.query.count() == 0:
            for i, name in enumerate(BRANDS):
                db.session.add(Brand(name=name, order=i))
            print(f"* {len(BRANDS)} marcas creadas.")
        else:
            print("* Marcas ya existentes.")

        # --- Certificados -------------------------------------------------
        if Certificate.query.count() == 0:
            for c in CERTIFICATES:
                data = {k: v for k, v in c.items() if k != "tests"}
                cert = Certificate(code=new_cert_code(), **data)
                db.session.add(cert)
                db.session.flush()
                for i, row in enumerate(c.get("tests", [])):
                    no, wl, pw, val, ok = row
                    db.session.add(CertificateTest(
                        certificate_id=cert.id, order=i, test_no=no,
                        wavelength=wl, power=pw, wavelength_value=val, approved=ok,
                    ))
            print(f"* {len(CERTIFICATES)} certificados de ejemplo creados.")
        else:
            print("* Certificados ya existentes.")

        # Asegura que todos los certificados tengan codigo de verificacion.
        missing = Certificate.query.filter(
            (Certificate.code == None) | (Certificate.code == "")  # noqa: E711
        ).all()
        for cert in missing:
            cert.code = new_cert_code()
        if missing:
            print(f"* {len(missing)} certificados recibieron codigo de verificacion.")

        # --- Galeria ------------------------------------------------------
        if GalleryImage.query.count() == 0:
            for i in range(1, 7):
                db.session.add(GalleryImage(
                    title=f"Trabajo de empalmaria {i}",
                    image="/static/img/placeholder.svg",
                    album="Proyectos",
                    order=i,
                ))
            print("* 6 imagenes de galeria de ejemplo creadas.")
        else:
            print("* Galeria ya existente.")

        db.session.commit()
        print("\nListo. Ejecute 'python run.py' y abra http://127.0.0.1:5000")
        print("Panel de administracion: http://127.0.0.1:5000/admin")


if __name__ == "__main__":
    seed()
