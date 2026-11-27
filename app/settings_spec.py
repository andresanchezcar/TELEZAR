"""Definicion canonica de los ajustes del sitio.

Se usa tanto desde ``seed.py`` (creacion inicial) como desde
``app.init_database`` (para agregar ajustes nuevos en bases existentes sin
perder los valores ya guardados).
"""

SETTINGS = [
    # (key, label, section, field_type, value)
    ("site_name", "Nombre del sitio", "Identidad", "text", "TELEZAR COMUNICACIONES"),
    ("site_tagline", "Eslogan", "Identidad", "text",
     "Soluciones integrales en redes, fibra optica y telecomunicaciones"),
    ("site_logo", "Logo", "Identidad", "image", ""),
    ("favicon", "Favicon", "Identidad", "image", ""),
    ("company_nit", "NIT de la empresa", "Identidad", "text", ""),
    ("company_legal_rep", "Representante legal", "Identidad", "text", ""),

    ("site_url", "Dominio publico (canonical, sitemap, redes)", "SEO", "text",
     "https://telezarcomunicaciones.com"),
    ("seo_keywords", "Palabras clave (SEO)", "SEO", "text",
     "comunicaciones, fibra optica, redes, telecomunicaciones, OTDR, fusionadoras, certificacion de equipos"),
    ("og_image", "Imagen para compartir en redes (Open Graph)", "SEO", "image", ""),

    ("hero_badge", "Insignia del hero", "Hero (Inicio)", "text",
     "Especialistas en fibra optica"),
    ("hero_title", "Titulo principal", "Hero (Inicio)", "text",
     "Reparacion, Mantenimiento y Certificacion de Equipos de Fibra Optica"),
    ("hero_subtitle", "Subtitulo", "Hero (Inicio)", "textarea",
     "Fusionadoras, OTDR, cortadoras, identificadores de trafico, OPM y mas equipos de cualquier tipo y marca. Contamos con el equipo humano y tecnico que su compania necesita."),
    ("hero_images", "Fotos del banner (varias)", "Hero (Inicio)", "images", ""),

    ("home_video", "Video de presentacion (inicio)", "Video (Inicio)", "video", ""),

    ("about_title", "Titulo seccion Nosotros", "Sobre nosotros", "text",
     "TELEZAR COMUNICACIONES"),
    ("about_text", "Texto", "Sobre nosotros", "textarea-big",
     "Contamos con el equipo humano y tecnico que necesita su compania para acceder a lo ultimo de la tecnologia en instalacion, mantenimiento, soporte tecnico, certificacion, calibracion y reparacion de maquinas de empalme y demas equipos de fibra optica."),
    ("about_images", "Fotos del banner (varias)", "Sobre nosotros", "images", ""),
    ("about_badge_number", "Numero del distintivo", "Sobre nosotros", "text", "+10"),
    ("about_badge_text", "Texto del distintivo", "Sobre nosotros", "text",
     "anos de experiencia"),

    ("mission", "Mision", "Mision / Vision / Garantia", "textarea-big",
     "La mision de TELEZAR COMUNICACIONES es generar y fomentar soluciones que satisfagan las necesidades de nuestros clientes en el area de redes y telecomunicaciones, comprometiendonos con puntualidad, compromiso, eficiencia, eficacia y actitud positiva de parte de nuestros empleados, para asi lograr la permanencia en el mercado y obtener beneficios para nuestra sociedad."),
    ("vision", "Vision", "Mision / Vision / Garantia", "textarea-big",
     "La vision de TELEZAR COMUNICACIONES es ser una empresa lider en la prestacion de servicios de instalacion, mantenimiento, soporte tecnico, certificacion, calibracion y reparacion de maquinas de empalme, cortadoras, pinzas de trafico, OPM, VFL, OTDR y todo lo referente al servicio de laboratorio en equipos de telecomunicaciones."),
    ("guarantee", "Garantia", "Mision / Vision / Garantia", "textarea-big",
     "En concordancia con su mision, TELEZAR COMUNICACIONES se compromete a prestar un servicio en las areas de redes, camaras de vigilancia y telecomunicaciones de optima calidad, soportado en la implementacion, mantenimiento y mejoramiento continuo, con la participacion activa de personal calificado y comprometido con los principios y valores de la empresa."),

    ("phone", "Telefono principal", "Contacto", "text", "310 302 4059"),
    ("phone2", "Telefono secundario", "Contacto", "text", "314 324 9399"),
    ("whatsapp", "WhatsApp (solo numeros, ej. 573103024059)", "Contacto", "text",
     "573103024059"),
    ("address", "Direccion", "Contacto", "text", "Bogota, Colombia"),
    ("schedule", "Horario de atencion", "Contacto", "text",
     "Lunes a sabado, 24 horas de disponibilidad"),
    ("email_general", "Correo general", "Contacto", "text",
     "gerencia@telezarcomunicaciones.com"),
    ("email_ventas", "Correo de ventas", "Contacto", "text",
     "ventas@telezarcomunicaciones.com"),
    ("email_soporte", "Correo de soporte tecnico", "Contacto", "text",
     "soportetecnico@telezarcomunicaciones.com"),
    ("email_infosoporte", "Correo de informacion/soporte", "Contacto", "text",
     "infosoporte@telezarcomunicaciones.com"),

    ("facebook", "Facebook (URL)", "Redes sociales", "text",
     "https://www.facebook.com/profile.php?id=100008873479315"),
    ("instagram", "Instagram (enlace completo)", "Redes sociales", "text", ""),
    ("tiktok", "TikTok (enlace completo)", "Redes sociales", "text", ""),
    ("twitter", "X / Twitter (enlace completo)", "Redes sociales", "text",
     "https://twitter.com/TELEZAR4"),
    ("youtube", "YouTube (enlace completo)", "Redes sociales", "text", ""),
    ("linkedin", "LinkedIn (enlace completo)", "Redes sociales", "text", ""),
    ("telegram", "Telegram (enlace completo)", "Redes sociales", "text", ""),
    ("pinterest", "Pinterest (enlace completo)", "Redes sociales", "text", ""),
    ("threads", "Threads (enlace completo)", "Redes sociales", "text", ""),
    ("snapchat", "Snapchat (enlace completo)", "Redes sociales", "text", ""),
    ("discord", "Discord (enlace de invitación o perfil)", "Redes sociales", "text", ""),
    ("twitch", "Twitch (enlace completo)", "Redes sociales", "text", ""),

    ("catalog_text_venta", "Texto de la pagina de Ventas", "Catalogo", "textarea",
     "Ademas de capacitaciones y entrenamiento, en TELEZAR le podemos vender los articulos que necesita para que su proyecto sea un exito. Consulte precios y disponibilidad por WhatsApp."),
    ("catalog_text_alquiler", "Texto de la pagina de Alquiler", "Catalogo", "textarea",
     "Contamos con equipos con los cuales puede realizar sus trabajos, y nosotros se los alquilamos. Disponibilidad sujeta a revision."),

    ("cert_title", "Titulo seccion certificados", "Certificados", "text",
     "Genera tu certificado"),
    ("cert_text", "Texto seccion certificados", "Certificados", "textarea",
     "Digite el numero de serie del equipo para consultar y descargar su certificado."),
    ("cert_background", "Imagen de fondo de la pagina de certificados", "Certificados",
     "image", ""),

    ("footer_text", "Texto del pie de pagina", "Pie de pagina", "textarea",
     "Empresa especializada en instalacion, mantenimiento, soporte tecnico, certificacion, calibracion y reparacion de equipos de fibra optica."),
    ("copyright", "Linea de copyright", "Pie de pagina", "text",
     "TELEZAR COMUNICACIONES"),
]

# Ajustes antiguos que se migran a su equivalente multiple y luego se eliminan.
LEGACY_SETTINGS = {
    "hero_image": "hero_images",
    "about_image": "about_images",
}
