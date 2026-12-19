from pathlib import Path
from html import escape
import json
# Keep service model self-contained.
services=[
('conectividad','Conectividad','Conecta sin límites.','fiber','Fibra óptica · redes · suministro e instalación de equipos.',['Cableado estructurado Cat 5e, 6 y 6A; certificación y ordenamiento.','Fibra monomodo y multimodo, fusiones, MPO/MTP, pruebas OTDR y OLTS.','Suministro e instalación de equipos: routers, switches, WiFi, servidores, telefonía IP y equipos activos.']),
('infraestructura','Infraestructura crítica','Mantén tu operación en marcha.','data','Data centers · UPS · climatización de precisión.',['Diseño y construcción de centros de datos, piso falso y pasillos fríos/calientes.','UPS, PDU, ATS, STS, redundancia eléctrica y climatización de precisión.','Monitoreo, interconexión y mantenimiento preventivo.']),
('energia','Energía','Energía confiable para crecer.','solar','Sistemas eléctricos · tierra para telecomunicaciones · energía solar.',['Instalaciones comerciales y residenciales, acometidas y paneles.','Sistemas de tierra para telecomunicaciones y eléctricos, pararrayos y protección de sobretensión.','Fotovoltaicos OnGrid y OffGrid, baterías, LED, auditorías y mantenimiento.']),
('seguridad','Seguridad electrónica','Protege lo que importa.','security','CCTV · control de acceso · alarmas.',['CCTV IP y analógico, cámaras PTZ, video wall y NVR/DVR/VMS.','Reconocimiento de placas, control de acceso y alarmas contra intrusos.','Cercas eléctricas, monitoreo remoto y mantenimiento.']),
('incendios','Protección contra incendios','Anticípate al riesgo.','fire-v4','Detección temprana · supresión · integración.',['Detectores de humo y temperatura, centrales FACU y detección temprana.','Supresión con agentes limpios e integración con sistemas de acceso y climatización.','Mantenimiento preventivo y correctivo, coordinación de inspecciones.']),
('entornos','Entornos inteligentes','Mejora la comunicación y operación.','media','Multimedia · sistemas hospitalarios · servicios generales.',['Audio para auditorios, comercios y centros educativos; audio de evacuación.','Sistemas paciente-enfermera, multimedia y automatización.','Mantenimiento de infraestructura y contratos con personal en sitio.'])]
nav=[('index.html','Inicio'),('nosotros.html','Nosotros'),('servicios.html','Soluciones'),('proyectos.html','Proyectos'),('blog.html','Blog'),('contacto.html','Contacto')]
socials=[('https://www.facebook.com/ventasworkcorp','Facebook'),('https://www.instagram.com/workcorp/','Instagram'),('https://www.linkedin.com/company/workcorp-nicaragua/','LinkedIn'),('https://x.com/workcorpnic','X')]
def layout(title,desc,active,body):
 full_title=f"{title} | WORKCORP Nicaragua"
 entity={"@context":"https://schema.org","@type":"Organization","name":"WORKCORP Nicaragua","url":"https://workcorpnicaragua.com/","logo":"https://workcorp-nicaragua-v3.vercel.app/assets/logo.png","telephone":"+50558691157","email":"ventas@workcorpnicaragua.com","address":{"@type":"PostalAddress","streetAddress":"De los semáforos de Lozelsa, 1 c. al norte, 1 c. al este, casa 466","addressLocality":"Managua","addressCountry":"NI"},"sameAs":[u for u,n in socials]}
 metadata=f'<meta property="og:type" content="website"><meta property="og:locale" content="es_NI"><meta property="og:site_name" content="WORKCORP Nicaragua"><meta property="og:title" content="{escape(full_title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:image" content="https://workcorp-nicaragua-v3.vercel.app/assets/hero-v4.webp"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(full_title)}"><meta name="twitter:description" content="{escape(desc)}"><meta name="twitter:image" content="https://workcorp-nicaragua-v3.vercel.app/assets/hero-v4.webp"><script type="application/ld+json">{json.dumps(entity,ensure_ascii=False)}</script>'

 links=''.join(f'<a href="{href}" {"aria-current=page" if href==active else ""}>{label}</a>' for href,label in nav)
 social=''.join(f'<a href="{u}" target="_blank" rel="noopener noreferrer">{n}</a>' for u,n in socials)
 page_css='<link rel="stylesheet" href="about.css?v=6.14.7">' if active=="nosotros.html" else '<link rel="stylesheet" href="portfolio.css?v=6.14.1">' if active in ("index.html","proyectos.html") or "service-showcase" in body else ""
 app_version="6.14.3" if active in ("index.html","contacto.html") else "6.12"
 header_css_version="6.14.9"
 refinement_css='<link rel="stylesheet" href="refinement.css?v=6.14.9">' if active=="index.html" else '<link rel="stylesheet" href="refinement.css?v=6.15.0">' if active=="contacto.html" else '<link rel="stylesheet" href="refinement.css?v=6.14.6">' if active=="proyectos.html" else ""
 return f'''<!doctype html><html lang="es-NI"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{escape(desc)}"><meta name="theme-color" content="#030609"><meta name="robots" content="noindex, nofollow"><title>{escape(full_title)}</title>{metadata}<link rel="icon" href="assets/logo.png"><link rel="preload" href="assets/fonts/engineering-bold.woff" as="font" type="font/woff" crossorigin><link rel="stylesheet" href="styles.css?v={header_css_version}">{page_css}<link rel="stylesheet" href="mobile.css?v=6.14.2" media="(max-width:650px)">{refinement_css}</head><body><a class="skip" href="#contenido">Saltar al contenido</a><header class="header"><div class="nav-shell"><a class="logo" href="index.html" aria-label="WORKCORP Nicaragua, inicio"><img src="assets/logo.png" alt="WORKCORP Nicaragua" width="249" height="264"></a><nav id="primary-nav" aria-label="Navegación principal">{links}<a class="home-menu-diagnostic" href="contacto.html?objetivo=diagnostico">Solicitar diagnóstico gratuito</a></nav><a class="button nav-cta" href="contacto.html">Diagnóstico <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a><button type="button" class="menu" aria-expanded="false" aria-controls="primary-nav" aria-label="Abrir menú"><span></span><span></span></button></div><div class="reading-progress" aria-hidden="true"></div></header><main id="contenido">{body}</main><footer class="footer"><div class="wrap foot-grid"><div><a class="logo" href="index.html"><img src="assets/logo.png" alt="WORKCORP Nicaragua" width="249" height="264"></a><h2>Ingeniería para operaciones críticas.</h2></div><div><h3>Explorar</h3>{links}</div><div><h3>Información</h3><a href="nosotros.html#mision">Misión y visión</a><a href="nosotros.html#objetivos">Objetivos</a><a href="nosotros.html#faq">Preguntas frecuentes</a>{social}</div><div><h3>Managua, Nicaragua</h3><p>De los semáforos de Lozelsa, 1 c. al norte, 1 c. al este, casa 466.</p><a href="mailto:ventas@workcorpnicaragua.com">ventas@workcorpnicaragua.com</a><a href="tel:+50558691157">+505 5869 1157</a><a href="https://wa.me/50586882988" target="_blank" rel="noopener">WhatsApp: +505 8688 2988</a></div></div><div class="wrap mobile-foot"><a class="logo" href="index.html"><img src="assets/logo.png" alt="WORKCORP Nicaragua" width="249" height="264"></a><p>Ingeniería para operaciones críticas.</p><a class="mobile-whatsapp" href="https://wa.me/50558691157" target="_blank" rel="noopener">WhatsApp · +505 5869 1157</a><details><summary>Explorar</summary><div>{links}</div></details><details><summary>Contacto e información</summary><div><a href="tel:+50558691157">Teléfono: +505 5869 1157</a><a href="https://wa.me/50586882988" target="_blank" rel="noopener">WhatsApp alternativo: +505 8688 2988</a><a href="mailto:ventas@workcorpnicaragua.com">ventas@workcorpnicaragua.com</a><a href="nosotros.html#mision">Misión y visión</a><a href="nosotros.html#objetivos">Objetivos</a><a href="nosotros.html#faq">Preguntas frecuentes</a><p>De los semáforos de Lozelsa, 1 c. al norte, 1 c. al este, casa 466. Managua, Nicaragua.</p></div></details><div class="mobile-social">{social}</div></div><div class="wrap footer-bottom"><span>© 2026 WORKCORP Nicaragua</span></div></footer><script type="module" src="app.js?v={app_version}"></script></body></html>'''
def cta():
 return '''<section class="cta"><div class="wrap cta-content reveal"><p class="eyebrow">WORKCORP Nicaragua</p><h2><span class="desktop-wording">Hablemos de tu proyecto.</span><span class="mobile-wording">Hablemos de tu proyecto.</span></h2><div class="cta-lower"><p><span class="desktop-wording">Cuéntanos qué necesitas proteger, conectar o mejorar. El diagnóstico inicial es gratuito.</span><span class="mobile-wording">Tu diagnóstico inicial es gratuito.</span></p><a href="contacto.html" class="button white"><span class="desktop-wording">Solicitar diagnóstico gratuito</span><span class="mobile-wording">Solicitar diagnóstico</span> <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a></div></div></section>'''
def scene(s,i):
 key,title,head,img,desc,items=s
 return f'''<article class="scene scene-{key}{" scene-wide" if i in [0,3] else ""} reveal"><a class="scene-link" href="{service_url(key)}" aria-label="Explorar {title}"><div class="scene-media"><img class="parallax-image" src="assets/{img}.webp" width="1120" height="740" alt="{title}: imagen ilustrativa" loading="lazy" decoding="async"></div><div class="scene-shade"></div><div class="scene-copy"><p>{title}</p><h3>{head}</h3><span class="scene-description">{desc}</span></div><span class="scene-arrow" aria-hidden="true"><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a></article>'''
articles=[
{
"category":"Entornos inteligentes",
"title":"Tecnología que acompaña el cuidado hospitalario",
"slug":"blog-tecnologia-hospitalaria.html",
"intro":"Cómo planificar sistemas de comunicación y multimedia que respondan a las necesidades de los espacios de atención médica.",
"service":"entornos",
"sections":[
("Comenzar por las personas","Una infraestructura hospitalaria tiene que responder a quienes la utilizan: pacientes, personal clínico, recepción y equipos de mantenimiento. Antes de seleccionar dispositivos conviene entender cómo circula la información, qué espacios necesitan comunicación y qué tareas deben recibir prioridad."),
("Diseñar sistemas que trabajen juntos","La comunicación paciente-enfermera, el audio institucional y los recursos multimedia cumplen funciones distintas. El valor está en planificarlos como parte de una infraestructura coordinada, con una distribución adecuada de los equipos, accesos definidos y posibilidades de mantenimiento."),
("Pensar también en la operación diaria","Una instalación no termina cuando los equipos se encienden. Es importante considerar las necesidades de capacitación, documentación, soporte y futuras ampliaciones. El personal responsable debe conocer cómo solicitar ayuda y qué procedimientos seguir ante una incidencia."),
("Antes de iniciar un proyecto","Identifica las áreas críticas, los sistemas existentes y las expectativas del equipo responsable. Una evaluación inicial permite definir prioridades y diseñar una propuesta que se ajuste a la realidad del establecimiento.")
]},
{
"category":"Energía e infraestructura",
"title":"La continuidad operativa empieza con una estrategia energética",
"slug":"blog-continuidad-energetica.html",
"intro":"Un enfoque práctico para evaluar el respaldo eléctrico, las oportunidades de eficiencia y el crecimiento de una operación empresarial.",
"service":"energia",
"sections":[
("Conocer la operación antes de invertir","No todos los equipos tienen la misma importancia para un negocio. Una evaluación debe distinguir las funciones que necesitan continuidad, las cargas que pueden esperar y los periodos en los que la demanda cambia. Ese conocimiento facilita una conversación técnica sobre prioridades."),
("Eficiencia y respaldo son decisiones complementarias","Reducir consumos y contar con respaldo responden a objetivos diferentes. La eficiencia busca aprovechar mejor los recursos; la continuidad busca limitar interrupciones. Un proyecto puede considerar ambas necesidades, evaluando qué tecnologías son apropiadas para el sitio y su operación."),
("Dónde encaja la energía solar","La incorporación de energía solar merece una evaluación específica de consumo, espacio disponible, presupuesto y objetivos. No existe una configuración universal: el diseño debe considerar las condiciones reales de cada empresa y ser validado por personal calificado."),
("Preparar la infraestructura para crecer","Documentar la instalación, planificar el mantenimiento y prever ampliaciones ayuda a evitar que una mejora se convierta en una limitación. La asesoría técnica permite definir el alcance de la solución antes de adquirir equipos.")
]},
{
"category":"Seguridad electrónica",
"title":"Seguridad inteligente: más allá de instalar cámaras",
"slug":"blog-seguridad-inteligente.html",
"intro":"Qué tener en cuenta al evaluar videovigilancia, control de acceso y una estrategia integral de protección empresarial.",
"service":"seguridad",
"sections":[
("Entender qué se necesita proteger","Una estrategia comienza con las características de la organización: sus espacios, activos, personas y procesos. Las prioridades de una oficina no son necesariamente las mismas que las de una bodega o una operación industrial. Identificar las necesidades permite orientar la propuesta."),
("Integrar los sistemas con un propósito","Videovigilancia, control de acceso y alarmas cumplen funciones complementarias. Evaluarlos de forma conjunta ayuda a definir qué información necesitan los responsables de seguridad y cómo deben administrarse los equipos. La elección debe responder al contexto, no únicamente a la cantidad de dispositivos."),
("La gestión es parte de la protección","Conviene definir responsables, permisos de acceso a la información, conservación de registros y procedimientos de atención de incidencias. Estas decisiones deben respetar la privacidad de las personas y las obligaciones aplicables a la organización."),
("Diseñar para el largo plazo","La documentación, el mantenimiento y la posibilidad de ampliar el sistema forman parte de una instalación bien planificada. Antes de elegir equipos, conversa con un especialista sobre la infraestructura existente y las prioridades de tu empresa.")
]}
]
icons={
"server":'<rect x="3" y="3" width="18" height="8" rx="1"/><rect x="3" y="13" width="18" height="8" rx="1"/><path d="M7 7h1m3 0h6M7 17h1m3 0h6"/>',
"fire":'<path d="M12 2c4 6 7 9 7 13a7 7 0 0 1-14 0c0-3 2-6 3-7 0 3 2 4 3 4 1-3 2-6 1-10z"/>',
"screen":'<rect x="2" y="3" width="20" height="14" rx="1"/><path d="M8 21h8m-4-4v4"/>',
"certificate":'<rect x="4" y="2" width="16" height="15" rx="1"/><path d="M8 6h8m-8 4h8M9 17v5l3-2 3 2v-5"/>',
"hospital":'<path d="M4 3h16v18H4zM9 21v-5h6v5M12 6v6m-3-3h6"/>',
"bell":'<path d="M10 20a2 2 0 0 0 4 0M5 17h14l-2-4V9a5 5 0 0 0-10 0v4z"/>',
"network":'<rect x="8" y="2" width="8" height="6" rx="1"/><rect x="2" y="16" width="8" height="6" rx="1"/><rect x="14" y="16" width="8" height="6" rx="1"/><path d="M12 8v4H6v4m6-4h6v4"/>',
"team":'<circle cx="12" cy="7" r="4"/><path d="M4 21v-2a8 5 0 0 1 16 0v2z"/>',
"energy":'<path d="M13 2 3 14h8l-1 8 11-13h-9z"/>',
"chart":'<path d="M3 3v18h18M7 16l5-6 4 2 5-6"/>',
"battery":'<rect x="2" y="6" width="18" height="12" rx="2"/><path d="M22 10v4M6 12h10"/>',
"solar":'<circle cx="12" cy="12" r="4"/><path d="M12 2v3m0 14v3M2 12h3m14 0h3M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2"/>',
"security":'<path d="M12 2 3 6v6c0 5 5 8 9 10 4-2 9-5 9-10V6zM8 12l3 3 5-6"/>',
"camera":'<rect x="2" y="5" width="14" height="11" rx="2"/><path d="M16 9l6-3v9l-6-3M8 16v5m-4 0h8"/>',
"eye":'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
"check":'<path d="M5 12l4 4 10-10"/>',
"clipboard":'<rect x="5" y="4" width="14" height="18" rx="2"/><path d="M9 2h6v4H9zM9 11h6m-6 5h6"/>'
}
def icon(key):
 return '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+icons[key]+'</svg>'
visuals={
"entornos":{"photo":"hospital.webp","alt":"Vista ilustrativa de un pasillo hospitalario y una estación de enfermería","icon":"hospital","short":"Comunicación hospitalaria","diagram":"De la solicitud a la atención","type":"flow","steps":[("bell","Solicitud","El paciente activa una llamada."),("network","Comunicación","El sistema dirige el aviso según su configuración."),("team","Atención","El personal recibe y gestiona la solicitud.")],"note":"Flujo conceptual de comunicación; la configuración se adapta a cada establecimiento.","check":["Áreas y usuarios que necesitan comunicación.","Integración con los sistemas existentes.","Capacitación, mantenimiento y soporte definidos."]},
"energia":{"photo":"energia.webp","alt":"Vista ilustrativa de una instalación fotovoltaica comercial al atardecer","icon":"energy","short":"Continuidad energética","diagram":"Tres decisiones complementarias","type":"layers","steps":[("chart","Eficiencia","Evaluar cuándo y dónde se consume energía."),("battery","Respaldo","Definir qué funciones requieren continuidad."),("solar","Generación solar","Evaluar si la infraestructura y el perfil de consumo son adecuados.")],"note":"Marco de planificación, no un esquema de conexión eléctrica ni una promesa de ahorro.","check":["Consumo, demanda y horarios de operación.","Equipos que requieren respaldo y tiempo de continuidad.","Espacio, condiciones del sitio y mantenimiento."]},
"seguridad":{"photo":"seguridad.webp","alt":"Vista ilustrativa de un centro de monitoreo y una cámara de vigilancia","icon":"security","short":"Gestión de seguridad","diagram":"De la información a una respuesta coordinada","type":"flow","steps":[("camera","Detectar","Recibir información de los sistemas de seguridad."),("eye","Verificar","Revisar la información según los procedimientos definidos."),("check","Responder","El personal autorizado gestiona la situación y registra la incidencia.")],"note":"Modelo conceptual de gestión, sujeto a los procedimientos y permisos de cada organización.","check":["Áreas y activos que se busca proteger.","Responsables, permisos y privacidad.","Mantenimiento y procedimientos documentados."]}
}
def journal_diagram(v):
 nodes=''.join(f'<li><span class="diagram-icon">{icon(i)}</span><h3>{escape(k)}</h3><p>{escape(d)}</p></li>' for i,k,d in v["steps"])
 return f'<figure class="journal-diagram diagram-{v["type"]}"><figcaption><h2>{escape(v["diagram"])}</h2></figcaption><ol class="diagram-nodes">{nodes}</ol><p class="diagram-note">{escape(v["note"])}</p></figure>'
def article_list(expanded=False):
 if expanded:
  return '<div class="journal-index">'+''.join(f'<a class="journal-tile journal-{a["service"]}" href="{a["slug"]}"><div class="journal-tile-art">{icon(visuals[a["service"]]["icon"])}</div><div class="journal-tile-copy"><p class="eyebrow">{a["category"]}</p><h2>{a["title"]}</h2><p>{a["intro"]}</p><span class="text-link">Leer artículo <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></span></div></a>' for a in articles)+'</div>'
 return '<div class="article-list">'+''.join(f'<a href="{a["slug"]}" class="article-row"><div><p>{a["category"]}</p><h3>{a["title"]}</h3></div><span aria-hidden="true"><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a>' for a in articles)+'</div>'
brands=[('Cisco','cisco.png',300,300),('Dell Technologies','dell.png',300,300),('HP','hp.png',300,300),('Hikvision','hikvision.png',300,40),('Hanwha','hanwha.png',300,300),('Fortinet','fortinet.png',300,200),('Schneider Electric','schneider.png',300,91),('FM-200','fm200.jpg',300,200)]
def brand_group(duplicate=False):
 return '<div class="brand-group"'+(' aria-hidden="true"' if duplicate else '')+'>'+''.join(f'<div class="brand-item brand-{file.split(".")[0]}"><img src="assets/brands/{file}" alt="{"" if duplicate else name}" width="{w}" height="{h}" loading="lazy" decoding="async"></div>' for name,file,w,h in brands)+'</div>'
def brand_carousel():
 return '<div class="wrap brand-carousel"><div class="brand-window" aria-label="Marcas y tecnologías del ecosistema WORKCORP"><div class="brand-track">'+brand_group()+brand_group(True)+'</div><button type="button" class="brand-motion-surface" aria-label="Pausar animación de marcas" aria-pressed="false" title="Pausar animación de marcas"></button></div></div>'
service_specs={
"conectividad":{
"seo":"Cableado estructurado, fibra óptica y redes en Nicaragua",
"intro":"Diseño, instalación, certificación y mantenimiento de infraestructura de telecomunicaciones para organizaciones de todos los tamaños.",
"icon":"network","alt":"Ilustración de una instalación de cableado de red y fibra óptica ordenada",
"groups":[
("cableado-estructurado","Cableado estructurado",["Categorías 5e, 6 y 6A.","Cableado de cobre y CCA, sujeto a las especificaciones y normas aplicables al proyecto.","Certificación de cableado con equipos Fluke DSX-5000.","Etiquetado y ordenamiento de cuartos de telecomunicaciones.","Montaje de equipos y migración de sistemas de misión crítica."]),
("fibra-optica","Fibra óptica",["Enlaces interiores y exteriores.","Fibra monomodo OS1 y OS2; multimodo OM1, OM2, OM3 y OM4.","Conectividad MPO/MTP.","Fusiones y certificaciones OTDR y OLTS.","Terminaciones mecánicas, media converters y transceivers."]),
("equipos-activos","Suministro e instalación de equipos activos",["Routers y switches de núcleo (core), distribución y acceso.","Sistemas inalámbricos WiFi.","Servidores e hiperconvergencia.","Centrales telefónicas IP y analógicas.","Suministro, montaje e integración de equipos."])]},
"infraestructura":{
"seo":"Diseño y construcción de data centers en Nicaragua",
"intro":"Infraestructura crítica para centros de datos: diseño, construcción, respaldo eléctrico, climatización de precisión y mantenimiento especializado.",
"icon":"server","alt":"Ilustración de un pasillo frío de centro de datos con racks y climatización",
"groups":[
("data-center","Data Center",["Instalación de piso falso y pasillos fríos y calientes.","UPS, PDU, ATS y STS.","Mantenimiento general y preventivo.","Interconexión de cableado Cat 6A y fibra óptica.","Sistemas eléctricos redundantes y ordenamiento de equipos."]),
("ups-aires-precision","UPS y aires de precisión",["Suministro e instalación de UPS y aires acondicionados críticos.","Monitoreo remoto de temperatura y humedad.","Integración con los sistemas de detección y supresión de incendios.","Suministro y mantenimiento de UPS."]),
("diseno-construccion","Diseño y construcción de centros de datos",["Cableado estructurado, fibra óptica monomodo y multimodo.","Infraestructura eléctrica y de telecomunicaciones para data centers.","Detección y supresión de incendios con agentes limpios para salas de cómputo.","CCTV/VSS, control de acceso electrónico y alarmas contra intrusos.","Sistemas eléctricos comerciales, residenciales y especializados para centros de datos.","Sistemas paciente–enfermera, audio de evacuación y multimedia cableado o inalámbrico, según el alcance del proyecto."])]},
"energia":{
"seo":"Sistemas eléctricos, puesta a tierra y energía solar en Nicaragua",
"intro":"Diseño, instalación, mantenimiento y asesoría para infraestructura eléctrica, sistemas de tierra y soluciones fotovoltaicas empresariales.",
"icon":"energy","alt":"Ilustración de un especialista trabajando en un panel eléctrico",
"groups":[
("tierra-telecomunicaciones","Sistemas de tierra para telecomunicaciones",["Diseño, instalación y mantenimiento preventivo de sistemas de tierra.","Mediciones y auditorías eléctricas.","Instalación de sistemas nuevos y mejoramiento de los existentes."]),
("sistemas-electricos","Sistemas eléctricos comerciales y residenciales",["Tomacorrientes generales y respaldados.","Paneles eléctricos y acometidas.","Sistemas de media y baja tensión.","Auditorías eléctricas.","Sistemas de tierra eléctricos, pararrayos y protección contra sobretensiones (SPD).","Iluminación LED interior y exterior.","Suministro y mantenimiento de UPS.","Automatización inteligente con Alexa y Google, según compatibilidad.","Mantenimientos generales y preventivos.","Gestión de trámites con los Bomberos de Nicaragua para aprobación de planos e inspección de instalaciones, según requisitos aplicables."]),
("energia-solar","Energía solar",["Suministro e instalación de paneles solares.","Sistemas fotovoltaicos OnGrid y OffGrid.","Mantenimiento preventivo y correctivo.","Sistemas de respaldo con baterías.","Asesoría y diseño personalizado."])]},
"seguridad":{
"seo":"CCTV, control de acceso y seguridad electrónica en Managua",
"intro":"Suministro, instalación e integración de videovigilancia, control de acceso y alarmas para instalaciones empresariales.",
"icon":"security","alt":"Ilustración de una entrada corporativa con cámara y lector de acceso",
"groups":[
("camaras-cctv","Cámaras y seguridad electrónica",["Cámaras IP y analógicas: domo, bullet y PTZ.","Video wall, pantallas para CCTV, grabadores NVR/DVR y plataformas VMS.","Reconocimiento de placas LPR y rostros, sujeto a los requisitos de privacidad y uso aplicables.","Capacitación de personal e integración con Alexa y Google, según compatibilidad.","Mantenimiento preventivo y correctivo."]),
("control-acceso","Control de acceso electrónico",["Diseño e instalación de sistemas de control de acceso.","Integración con cámaras, alarmas y sistemas de protección de instalaciones."]),
("cercas-alarmas","Cercas eléctricas y alarmas",["Instalación de cercas eléctricas y alarmas contra intrusos cableadas e inalámbricas.","Monitoreo remoto.","Mantenimiento preventivo y correctivo."])]},
"incendios":{
"seo":"Detección y supresión de incendios en Nicaragua",
"intro":"Sistemas de detección temprana, notificación, supresión e integración para proteger infraestructura y entornos críticos.",
"icon":"fire","alt":"Ilustración de un panel de alarma y tuberías de seguridad industrial",
"groups":[
("deteccion","Detección y notificación",["Detectores de humo y temperatura, centrales de incendio FACU.","Detección temprana VESDA de Xtralis.","Integración con control de acceso y sistemas de aire de precisión."]),
("supresion","Supresión de incendios",["Soluciones con agentes limpios, incluyendo marcas y tecnologías NOVEC 1230, Amerex y FM-200 citadas en el portafolio, sujetas a disponibilidad y requisitos aplicables.","Integración de los sistemas de detección y supresión."]),
("mantenimiento-incendios","Mantenimiento e inspecciones",["Mantenimiento preventivo y correctivo de sistemas de detección y supresión.","Gestión de inspecciones y aprobaciones de planos según requisitos aplicables."])]},
"entornos":{
"seo":"Audio, multimedia y sistemas hospitalarios en Nicaragua",
"intro":"Sistemas de comunicación, multimedia y mantenimiento integral para hospitales, comercios, centros educativos y otras organizaciones.",
"icon":"screen","alt":"Ilustración de un auditorio con sistemas profesionales de audio y proyección",
"groups":[
("audio-multimedia","Audio y multimedia",["Sonido para restaurantes, auditorios, salas de reuniones, escuelas, centros comerciales, universidades e iglesias.","Audio de evacuación para hospitales y comercios.","Fusiones y certificaciones OTDR/OLTS cuando el proyecto requiere infraestructura de fibra óptica.","Cableado VGA y HDMI, soluciones inalámbricas HDMI y VGA.","Integración con sistemas de audio y automatización de escenas."]),
("sistemas-hospitalarios","Sistemas hospitalarios",["Sistemas de llamada paciente–enfermera.","Audiovisuales, audio de evacuación y multimedia cableado e inalámbrico.","Integración con infraestructura tecnológica según el alcance."]),
("servicios-generales","Servicios generales",["Mantenimiento de infraestructura: techos, albañilería, plomería, pintura, soldadura, limpieza y electricidad.","Construcciones livianas, mampostería y bases de concreto para generadores.","Contratos permanentes de mantenimiento con personal en sitio.","Mantenimiento de tecnología, detección y supresión de incendios y seguridad electrónica."])]}
}
credentials=[
("BICSI Technician","Infraestructura de telecomunicaciones","Competencias técnicas en instalación y soporte de infraestructura de telecomunicaciones."),
("Hikvision HCSP – CCTV","Hikvision Certified Security Professional","Diseño, configuración y administración de sistemas de videovigilancia Hikvision."),
("Hikvision HCSA – Access Control","Hikvision Certified Security Associate","Instalación y soporte de soluciones de control de acceso."),
("EXIN EPI CDCP","Certified Data Centre Professional","Conocimientos de diseño, operación y mantenimiento de centros de datos."),
("Leviton Copper and Optical Fiber","Communications Cabling Systems","Sistemas de cableado estructurado de cobre y fibra óptica."),
("Fluke Networks Versiv CCTT","Copper Certified Cabling Test Technician","Pruebas de cableado de cobre mediante equipos de diagnóstico Fluke."),
("NFPA 101","Formación · Open Ingeniería","Formación documentada sobre seguridad de ocupantes y protección contra incendios; es un código de referencia, no una certificación emitida por NFPA.")
]
def service_url(key):
 return f"servicios-{key}.html"
def service_icon(key):
 return icon(service_specs[key]["icon"])

ARROW='<svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg>'

# Customer outcomes and published portfolio evidence (2025 corporate PDF, pp. 24–25).
outcomes={
 'conectividad': ('Redes confiables para que tu equipo siga conectado.', ['Conectividad estable','Capacidad para crecer','Instalación y certificación'], 'Oficinas, comercios, industria y hospitales'),
 'infraestructura': ('Diseña una infraestructura crítica preparada para la continuidad operativa.', ['Respaldo energético','Control térmico','Mantenimiento preventivo'], 'Centros de datos, salas técnicas y operaciones críticas'),
 'energia': ('Mejora la confiabilidad de tu suministro y evalúa oportunidades de ahorro energético.', ['Continuidad energética','Protección eléctrica','Eficiencia y generación solar'], 'Edificios comerciales, industria y organizaciones'),
 'seguridad': ('Protege instalaciones, personas y activos con sistemas integrados.', ['Visibilidad de eventos','Control de accesos','Monitoreo e integración'], 'Comercios, empresas e instalaciones industriales'),
 'incendios': ('Reduce riesgos con detección temprana, notificación y protección especializada.', ['Detección oportuna','Integración de sistemas','Mantenimiento y verificación'], 'Edificios, centros de datos y entornos críticos'),
 'entornos': ('Mejora la comunicación y la operación diaria en instalaciones especializadas.', ['Comunicación efectiva','Audio y multimedia','Mantenimiento integral'], 'Hospitales, centros educativos, comercios y auditorios')
}
cases=[
 ('Industria','Compañía Cervecera de Nicaragua','Suministro, instalación y configuración de sistemas especiales.','000',24),
 ('Industria','DRAEXLMAIER','Suministro e instalación de sistemas especiales.','001',24),
 ('Salud','Hospital Militar','Participación tercerizada: culminación del diseño ITS y supervisión de instalación de sistemas especiales, incluido centro de datos y llamada paciente–enfermera.','002',25),
 ('Salud','Hospital Occidental de Managua y Hospital de Chinandega','Instalación y certificación de cableado estructurado, telefonía IP, fibra óptica, videovigilancia, control de acceso, alarma de incendios y centro de datos.','003',25),
 ('Salud','Hospital HEODRA, León','Suministro de materiales, instalación y certificación de sistemas tecnológicos mencionados en el portafolio.','005',25)
]
case_meta={
 '000':('cervecera','Sistemas especiales en instalaciones industriales.','entornos','Integración de sistemas'),
 '001':('draexlmaier','Infraestructura tecnológica en entornos de producción.','entornos','Suministro e instalación'),
 '002':('hospital-militar','Diseño y supervisión de sistemas ITS en un entorno hospitalario.','infraestructura','Infraestructura crítica'),
 '003':('hospitales-occidental-chinandega','Conectividad, seguridad y centro de datos en instalaciones de salud.','conectividad','Redes e infraestructura hospitalaria'),
 '005':('heodra','Implementación y certificación de sistemas tecnológicos hospitalarios.','entornos','Sistemas especializados')
}
def case_card(c,full=False):
 sector,name,scope,img,page=c
 slug,focus,related,label=case_meta[img]
 photos=f'<img src="assets/projects/project-{img}.webp" alt="{escape(name)} — fotografía incluida en el portafolio corporativo" loading="lazy" decoding="async">'
 if img=='003': photos+='<img src="assets/projects/project-004.webp" alt="Hospital de Chinandega — fotografía del portafolio corporativo" loading="lazy" decoding="async">'
 detail=f'<div class="case-detail"><p><strong>Enfoque</strong><span>{escape(focus)}</span></p><p><strong>Alcance del proyecto</strong><span>{escape(scope)}</span></p></div>' if full else f'<p>{escape(scope)}</p>'
 action=f'<a href="{service_url(related)}" class="text-link">{escape(label)} {ARROW}</a><a href="contacto.html?sector={"salud" if sector=="Salud" else "industria"}&amp;servicio={related}" class="case-enquiry">Tengo un proyecto similar {ARROW}</a>' if full else f'<a class="text-link" href="proyectos.html#{slug}">Conocer el proyecto {ARROW}</a>'
 return f'<article class="case-card {"case-full" if full else "case-featured"}" id="{slug}"><a class="case-media {"case-double" if img=="003" else ""}" href="assets/WorkCorp_Nicaragua_Presentacion_2025.pdf#page={page}" target="_blank" rel="noopener" aria-label="Ver proyecto de {escape(name)} en el portafolio corporativo">{photos}</a><div class="case-copy"><p class="eyebrow">{sector}</p><h3>{escape(name)}</h3>{detail}{action}<a href="assets/WorkCorp_Nicaragua_Presentacion_2025.pdf#page={page}" target="_blank" rel="noopener" class="case-source">Portafolio corporativo · pág. {page} {ARROW}</a></div></article>'
def project_section(full=False):
 if full:
  return '<section class="project-proof wrap" id="proyectos"><div class="project-jump"><a href="#industria">Industria</a><a href="#salud">Salud</a></div>'+''.join(f'<section class="project-sector" id="{key}"><h2>{label}</h2><div class="case-grid">{"".join(case_card(c,True) for c in cases if c[0]==label)}</div></section>' for key,label in [('industria','Industria'),('salud','Salud')])+'</section>'
 chosen=[cases[0],cases[3],cases[1]]
 return '<section class="project-proof wrap" id="proyectos"><div class="section-heading"><div><p class="eyebrow">Experiencia documentada</p><h2><span class="desktop-wording">Ingeniería en proyectos reales.</span><span class="mobile-wording">Proyectos reales.</span></h2></div><p>Proyectos industriales y hospitalarios en Nicaragua.</p></div><div class="case-grid">'+''.join(case_card(c) for c in chosen)+'</div><a class="button outline" href="proyectos.html">Ver todos los proyectos '+ARROW+'</a></section>'
sectors=[
 ('salud','Salud','Tecnología al servicio del cuidado.','media.webp','Comunicación paciente–enfermera, redes, seguridad y centros de datos.','entornos','proyectos.html#salud','Ver experiencia hospitalaria'),
 ('industria','Industria','Protege la continuidad de tu producción.','solar.webp','Respaldo energético, conectividad y protección de instalaciones.','energia','proyectos.html#industria','Ver experiencia industrial'),
 ('empresas','Empresas e instituciones','Infraestructura que acompaña tu crecimiento.','fiber.webp','Redes, centros de datos, control de acceso y mantenimiento.','conectividad','servicios.html','Explorar soluciones')
]
def industry_section():
 cards=''.join(f'<article class="industry-card"><div class="industry-media"><img src="assets/{img}" alt="" loading="lazy" decoding="async"></div><div class="industry-copy"><p class="eyebrow">{name}</p><h3>{headline}</h3><p>{description}</p><a class="text-link" href="{link}">{label} {ARROW}</a><a class="button outline" href="contacto.html?sector={key}">Solicitar diagnóstico {ARROW}</a></div></article>' for key,name,headline,img,description,service,link,label in sectors)
 subtitles={'salud':'Entornos hospitalarios','industria':'Continuidad operativa','empresas':'Infraestructura empresarial'}
 mobile=''.join(f'<a class="sector-row" href="{link}"><img src="assets/{img}" alt="" loading="lazy" decoding="async"><span><strong>{name}</strong><small>{subtitles[key]}</small></span>{ARROW}</a>' for key,name,headline,img,description,service,link,label in sectors)
 return f'<section id="sectores" class="industry-section wrap"><div class="section-heading"><div><p class="eyebrow">Soluciones por sector</p><h2><span class="desktop-wording">Soluciones para<br>tu entorno.</span><span class="mobile-wording">Soluciones por sector.</span></h2></div><p>Explora las soluciones según el entorno de tu empresa.</p></div><div class="industry-grid">{cards}</div><nav class="mobile-sectors" aria-label="Sectores de especialización">{mobile}</nav></section>'
def systems_map():
 order=['infraestructura','conectividad','energia','seguridad','incendios','entornos']
 labels={'infraestructura':'Data Center','conectividad':'Conectividad','energia':'Energía','seguridad':'Seguridad','incendios':'Incendios','entornos':'Multimedia'}
 tiles=''.join(f'<a class="orbit-service" href="{service_url(k)}"><span class="orbit-glyph" aria-hidden="true"><span class="orbit-ring"></span><span class="orbit-core">{service_icon(k)}</span></span><span class="orbit-label">{labels[k]}</span></a>' for k in order)
 return f'<section class="engineering-section wrap engineering-orbit" id="sistemas"><div class="section-heading"><div><h2><span class="desktop-wording">Infraestructura integrada.</span><span class="mobile-wording">Nuestras soluciones.</span></h2></div></div><nav class="orbit-grid" aria-label="Especialidades de ingeniería">{tiles}</nav><div class="orbit-footer"><a class="button outline" href="servicios.html">Explorar todas las soluciones {ARROW}</a></div></section>'

figures=[('876','Proyectos integrales'),('15','Años de experiencia'),('35','Socios estratégicos'),('2569','Clientes satisfechos')]
home=f'''<section class="hero"><div class="hero-media hero-cinematic" aria-hidden="true"><img class="hero-frame is-active" src="assets/hero/workcorp-signature.webp" alt="" width="1536" height="1024" fetchpriority="high"></div><div class="hero-shade"></div><div class="signature-edge" aria-hidden="true"></div><div class="wrap hero-content"><img class="mobile-hero-logo" src="assets/logo.png" alt="WORKCORP Nicaragua" width="249" height="264"><p class="hero-credibility">15+ años de experiencia en Nicaragua</p><h1><span class="hero-desktop-title"><span>Ingeniería para operaciones críticas.</span></span><span class="hero-mobile-title">Ingeniería para operaciones críticas.</span></h1><div class="hero-bottom"><p><span class="hero-desktop-deck">Diseño, instalación y soporte de centros de datos, redes, energía y seguridad.</span><span class="hero-mobile-deck">Diseño, instalación y soporte de centros de datos, redes, energía y seguridad.</span></p><div class="hero-actions"><a class="button" href="contacto.html?objetivo=diagnostico">Solicitar diagnóstico gratuito <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a><a class="hero-secondary" href="servicios.html">Explorar soluciones <svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></a></div></div></div><a href="#ecosistema" class="scroll-cue" aria-label="Desplazarse al ecosistema tecnológico"><span></span> Explorar</a></section>
<section class="technology" id="ecosistema"><div class="wrap tech-top"><div><p class="eyebrow">Ecosistema tecnológico</p><h2>Tecnología de referencia.</h2></div><p>Marcas aliadas, tecnologías y credenciales de nuestro portafolio corporativo.</p></div>{brand_carousel()}<div class="wrap cert-strip"><span>BICSI Technician</span><span>EXIN EPI CDCP</span><span>Fluke CCTT</span><span>Hikvision HCSP / HCSA</span><span>Leviton</span><a href="servicios.html#certificaciones">Ver todas las credenciales <svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></a></div></section>
<section class="proof" id="experiencia"><div class="wrap proof-head"><p class="eyebrow">Experiencia que se construye</p><span>Cifras publicadas por WORKCORP</span></div><div class="wrap metric-grid">{''.join(f'<div class="metric reveal"><strong><span class="count" data-count="{n}">{int(n):,}</span><sup>+</sup></strong><span>{label}</span></div>' for n,label in figures)}</div></section>
<div class="project-band">{project_section()}</div>
{systems_map()}
{industry_section()}
<section class="service-section quick-services" id="soluciones"><div class="wrap section-heading"><div><h2>Servicios de<br><em>alta especialización.</em></h2></div><a class="text-link" href="servicios.html">Ver portafolio completo {ARROW}</a></div><details class="wrap mobile-specialties"><summary>Servicios especializados {ARROW}</summary><div><a href="servicios-infraestructura.html#data-center">Data Center</a><a href="servicios-conectividad.html#fibra-optica">Fibra óptica</a><a href="servicios-energia.html#tierra-telecomunicaciones">Sistemas de tierra para telecomunicaciones</a><a href="servicios-conectividad.html#equipos-activos">Suministro e instalación de equipos</a></div></details><div class="wrap flagship-links reveal"><a href="servicios-infraestructura.html#data-center">Data Center <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a><a href="servicios-conectividad.html#fibra-optica">Fibra óptica <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a><a href="servicios-energia.html#tierra-telecomunicaciones">Sistemas de tierra para telecomunicaciones <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a><a href="servicios-conectividad.html#equipos-activos">Suministro e instalación de equipos <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a></div></section>
<section class="performance"><div class="wrap performance-content reveal"><p class="eyebrow">Beneficios para tu empresa</p><h2>Continuidad, seguridad y eficiencia.</h2><p class="mobile-benefit-line">Continuidad · Seguridad · Eficiencia</p><div class="benefits">{''.join(f'<div><strong>{k}</strong><p>{v}</p></div>' for k,v in [('Optimización','Reducción de tiempos y costos operativos.'),('Escalabilidad','Soluciones que crecen con tu empresa.'),('Soporte continuo','Acompañamiento técnico y estratégico.'),('Protección integral','Protección de activos y datos.'),('Eficiencia energética','Tecnología orientada a reducir consumo.'),('Visión de futuro','Infraestructura preparada para evolucionar.')])}</div></div></section>
<section class="blog-section wrap"><div class="section-heading reveal"><div><p class="eyebrow">Blog corporativo</p><h2><span class="desktop-wording">Guías de<br>infraestructura.</span><span class="mobile-wording">Perspectivas.</span></h2></div><a class="text-link" href="blog.html">Ver blog <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a></div>{article_list()}</section>
{cta()}'''
Path('index.html').write_text(layout('Infraestructura tecnológica y telecomunicaciones en Nicaragua','Diseño e instalación de data centers, fibra óptica, cableado estructurado, sistemas eléctricos y seguridad electrónica empresarial en Managua y toda Nicaragua.','index.html',home))
def gen_service_cards():
 catalog={
  "conectividad":("Conectividad","Cableado estructurado · fibra óptica · equipos activos","Conecta tu operación."),
  "infraestructura":("Centros de datos","Data center · UPS · climatización de precisión","Mantén tu operación en marcha."),
  "energia":("Energía","Sistemas eléctricos · tierra · energía solar","Respalda tu infraestructura."),
  "seguridad":("Seguridad electrónica","CCTV · control de acceso · alarmas","Protege personas y activos."),
  "incendios":("Protección contra incendios","Detección · supresión · mantenimiento","Anticípate al riesgo."),
  "entornos":("Sistemas especiales","Multimedia · hospitales · servicios generales","Mejora el entorno de trabajo.")
 }
 order=["infraestructura","conectividad","energia","seguridad","incendios","entornos"]
 return ''.join(f'<article id="{key}" class="showcase-service"><a href="{service_url(key)}" class="showcase-service-link"><div class="showcase-service-photo"><img src="assets/services/{key}.webp" alt="" width="510" height="382" loading="{("eager" if i<3 else "lazy")}" decoding="async"><span class="showcase-service-icon" aria-hidden="true">{service_icon(key)}</span></div><div class="showcase-service-copy"><h2>{escape(catalog[key][0])}</h2><p>{escape(catalog[key][2])}</p><span class="showcase-topics">{escape(catalog[key][1])}</span><span class="showcase-service-action">Explorar solución {ARROW}</span></div></a></article>' for i,key in enumerate(order))
credential_logos={
 "BICSI Technician":("assets/credentials/bicsi-tech.png","BICSI Technician",74,45),
 "Hikvision HCSP – CCTV":("assets/brands/hikvision.png","Hikvision",300,40),
 "Hikvision HCSA – Access Control":("assets/brands/hikvision.png","Hikvision",300,40),
 "EXIN EPI CDCP":("assets/credentials/exin.png","EXIN",230,100),
 "Leviton Copper and Optical Fiber":("assets/credentials/leviton.png","Leviton Network Solutions",116,61),
 "Fluke Networks Versiv CCTT":("assets/credentials/fluke-networks.png","Fluke Networks",218,56),
 "NFPA 101":("assets/credentials/open-ingenieria.png","Open Ingeniería",155,112)
}
def credential_logo(title):
 src,brand,w,h=credential_logos[title]
 return f'<span class="credential-logo"><img src="{src}" alt="{escape(brand)}" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'
def credential_section():
 return '<section id="certificaciones" class="credentials-section"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">Experiencia y formación técnica</p><h2>Certificaciones que<br><em>respaldan nuestra experiencia.</em></h2></div><p>Credenciales y formación publicadas en el portafolio corporativo de WORKCORP.</p></div><div class="credential-grid">'+''.join(f'<article class="credential-card reveal">{credential_logo(title)}<p class="eyebrow">{escape(issuer)}</p><h3>{escape(title)}</h3><p>{escape(desc)}</p></article>' for title,issuer,desc in credentials)+'</div><div class="credential-evidence"><a class="button outline" href="assets/WorkCorp_Nicaragua_Presentacion_2025.pdf#page=23" target="_blank" rel="noopener noreferrer">Ver documentación en el portafolio <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a><p>La documentación corresponde a miembros del equipo. Consultar vigencia y alcance antes de contratar.</p></div></div></section>'
servicebody=f"""<div class="service-showcase"><section class="wrap showcase-intro"><div><p class="eyebrow">Soluciones WORKCORP · Nicaragua</p><h1>Infraestructura que <em>trabaja para ti.</em></h1></div><div class="showcase-intro-aside"><p>Seis especialidades para conectar, proteger y mantener tu operación. Explora la solución que necesita tu empresa.</p><a class="text-link" href="contacto.html?objetivo=diagnostico">Solicitar diagnóstico gratuito {ARROW}</a></div></section><section class="wrap showcase-service-grid" aria-label="Áreas de especialización">{gen_service_cards()}</section><section class="wrap showcase-support"><div><h2>¿Necesitas integrar varios sistemas?</h2><p>Diseño, instalación y soporte adaptados a tu infraestructura.</p></div><a class="button outline" href="contacto.html?objetivo=diagnostico">Hablar con un especialista {ARROW}</a></section>{credential_section()}</div>{cta()}"""

Path('servicios.html').write_text(layout('Servicios de ingeniería e instalación tecnológica','Cableado estructurado, fibra óptica, centros de datos, energía solar, seguridad electrónica, sistemas contra incendios y mantenimiento en Nicaragua.','servicios.html',servicebody).replace('assets/hero-v4.webp','assets/services/overview.webp'))
for key,title,head,img,desc,items in services:
 data=service_specs[key]
 groups=''.join(f'<details id="{gid}" class="service-spec"><summary><h2>{escape(gtitle)}</h2><span aria-hidden="true">+</span></summary><ul>{"".join("<li>"+escape(item)+"</li>" for item in gitems)}</ul></details>' for gid,gtitle,gitems in data["groups"])
 related=''.join(f'<a href="{service_url(k)}" class="related-service">{service_icon(k)}<span>{escape(t)}</span><span aria-hidden="true"><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a>' for k,t,*_ in services if k!=key)
 body=f'''<article class="wrap service-landing"><a href="servicios.html" class="text-link service-back"><svg class="arrow-icon arrow-back" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M19 12H5m7 7-7-7 7-7"/></svg> Volver a soluciones</a><div class="service-landing-hero"><div><p class="eyebrow">Soluciones WORKCORP</p><h1>{escape(data["seo"])}</h1><p class="service-lead">{escape(outcomes[key][0])}</p><div class="outcome-chips">{"" .join(f"<span>{escape(x)}</span>" for x in outcomes[key][1])}</div><a href="contacto.html?servicio={key}" class="button">Solicitar diagnóstico gratuito <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a></div><figure><img src="assets/services/{key}.webp" width="510" height="382" alt="{escape(data["alt"])} (imagen ilustrativa)" fetchpriority="high"></figure></div><section class="spec-area"><div class="spec-intro"><span class="portfolio-icon">{service_icon(key)}</span><h2>Alcance técnico.</h2><p>{escape(data["intro"])}<br><strong class="service-audience">Ideal para:</strong> {escape(outcomes[key][2])}.</p><a class="text-link" href="contacto.html?servicio={key}">Consultar mi proyecto <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a></div><div class="spec-list">{groups}</div></section><section class="service-related"><h2>Soluciones complementarias.</h2><div class="related-services">{related}</div><a class="text-link" href="servicios.html#certificaciones">Ver certificaciones del equipo <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a></section></article>{cta()}'''
 Path(service_url(key)).write_text(layout(data["seo"],data["intro"],'servicios.html',body).replace('assets/hero-v4.webp','assets/services/'+key+'.webp'))
about=f'''<div class="about-editorial">
<section class="wrap about-intro">
  <div class="about-intro-copy">
    <p class="eyebrow">Sobre WORKCORP Nicaragua</p>
    <h1>La ingeniería detrás de <em>tu operación.</em></h1>
    <p class="about-lead">Somos un equipo especializado en infraestructura tecnológica. Diseñamos, instalamos y damos soporte a sistemas que ayudan a mantener tu empresa conectada, protegida y operativa.</p>
    <a class="button" href="contacto.html?objetivo=diagnostico">Solicitar diagnóstico gratuito {ARROW}</a>
  </div>
  <figure class="about-project">
    <a href="proyectos.html#hospital-militar" class="about-project-image" aria-label="Conocer el proyecto Hospital Militar"><img src="assets/projects/project-002.webp" alt="Hospital Militar, fotografía del portafolio corporativo de WORKCORP" width="825" height="555" fetchpriority="high"></a>
    <figcaption><div><strong>Hospital Militar · Managua</strong><p>Diseño ITS y supervisión de sistemas especiales, mediante participación tercerizada.</p></div><a class="text-link" href="proyectos.html#hospital-militar">Ver proyecto {ARROW}</a></figcaption>
  </figure>
</section>
<section class="about-trust" aria-label="Experiencia de WORKCORP"><div class="wrap">
  <div class="about-numbers">
    <div><strong>15<sup>+</sup></strong><span>Años de experiencia</span></div>
    <div><strong>879<sup>+</sup></strong><span>Conexiones</span></div>
    <div><strong>2,569<sup>+</sup></strong><span>Clientes satisfechos</span></div>
  </div>
  <div class="about-trust-foot"><span>Cifras publicadas por WORKCORP</span><a class="text-link" href="proyectos.html">Conoce nuestra experiencia {ARROW}</a></div>
</div></section>
<section class="about-philosophy" id="mision"><div class="wrap">
  <div class="about-philosophy-top"><div><p class="eyebrow">Nuestra misión y visión</p><h2>Tu confianza.<br> Nuestro compromiso.</h2></div>
  <div class="about-principles">
    <article><h3>Misión</h3><p>Ofrecer soluciones tecnológicas innovadoras y especializadas, con excelencia y un servicio confiable que aporte valor a cada proyecto.</p></article>
    <article><h3>Visión</h3><p>Ser el aliado estratégico de nuestros clientes, con soluciones de calidad, una inversión inteligente y atención ágil y personalizada.</p></article>
  </div></div>
  <div class="about-values"><h2>Nuestros valores</h2><div class="about-value-grid">
    <article><h3>Integridad</h3><p>Honramos nuestra palabra.</p></article>
    <article><h3>Excelencia</h3><p>Priorizamos calidad y eficiencia.</p></article>
    <article><h3>Innovación</h3><p>Buscamos mejores soluciones.</p></article>
    <article><h3>Agradecimiento</h3><p>Servimos con compromiso.</p></article>
  </div></div>
</div></section>
<section class="wrap about-method" id="objetivos">
  <div class="about-method-heading"><div><p class="eyebrow">Nuestros objetivos</p><h2>De la necesidad<br> a la solución.</h2></div><p>Integramos sistemas, tecnología y soporte para que cada inversión responda a las necesidades de tu negocio.</p></div>
  <div class="about-method-grid">
    <article>{icon("clipboard")}<h3>Entender tu operación</h3><p>Identificar necesidades y definir soluciones integrales que se ajusten a tu empresa.</p></article>
    <article>{icon("network")}<h3>Diseñar e implementar</h3><p>Aplicar tecnología actual y procesos de calidad para mejorar la productividad.</p></article>
    <article>{icon("check")}<h3>Acompañar tu crecimiento</h3><p>Dar soporte y mantenimiento para contribuir a la continuidad y el desarrollo sostenible.</p></article>
  </div>
  <a class="text-link" href="servicios.html#certificaciones">Conoce las credenciales de nuestro equipo {ARROW}</a>
</section>
<section class="about-resources"><div class="wrap about-resources-inner">
  <a class="about-cover" href="assets/WorkCorp_Nicaragua_Presentacion_2025.pdf" target="_blank" rel="noopener" aria-label="Abrir presentación corporativa PDF"><img src="assets/about-portfolio-cover.jpg" alt="Portada de la presentación corporativa de WORKCORP Nicaragua" width="720" height="405" loading="lazy"></a>
  <div><p class="eyebrow">Portafolio corporativo</p><h2>Conoce nuestro alcance.</h2><p>Servicios, referencias técnicas, credenciales y proyectos documentados en un solo lugar.</p><a class="button outline" href="assets/WorkCorp_Nicaragua_Presentacion_2025.pdf" download="WorkCorp_Nicaragua_Presentacion_2025.pdf">Descargar presentación PDF {ARROW}</a><span class="about-file">PDF · 26 páginas</span></div>
</div></section>
<section id="faq" class="wrap about-section faq-layout about-faq">
  <div class="faq-heading"><p class="eyebrow">Preguntas frecuentes</p><h2>Antes de iniciar<br> tu proyecto.</h2><p class="faq-intro">Respuestas para tomar una decisión con confianza.</p><a class="text-link" href="contacto.html?objetivo=diagnostico">Hablar con un especialista {ARROW}</a></div>
  <div class="faq faq-panel">
    <div class="faq-group"><h3>Tu proyecto</h3>
      <details><summary>¿El diagnóstico inicial tiene costo?</summary><p>No. El diagnóstico inicial es gratuito: identificamos tus necesidades y recomendamos una solución adecuada. <a href="contacto.html?objetivo=diagnostico">Solicitar diagnóstico.</a></p></details>
      <details><summary>¿Atienden a pymes y grandes empresas?</summary><p>Sí. Trabajamos con emprendimientos, pymes y corporaciones, adaptando el alcance a cada organización.</p></details>
      <details><summary>¿Pueden diseñar una solución a la medida?</summary><p>Sí. Definimos planes flexibles según tus necesidades, presupuesto y objetivos.</p></details>
      <details><summary>¿Atienden proyectos fuera de Managua?</summary><p>Sí. Tenemos sede en Managua y atendemos proyectos en todo Nicaragua, según disponibilidad.</p></details>
      <details><summary>¿Qué servicios ofrecen?</summary><p>Centros de datos, redes y fibra óptica, energía, seguridad electrónica, protección contra incendios y sistemas especiales. <a href="servicios.html">Ver soluciones y alcance técnico.</a></p></details>
    </div>
    <div class="faq-group"><h3>Sobre WORKCORP</h3>
      <details><summary>¿Quiénes son WORKCORP Nicaragua?</summary><p>Un grupo de empresas especializado en soluciones tecnológicas, consultoría, instalación y soporte para organizaciones de diversos sectores.</p></details>
      <details><summary>¿Cómo aseguran la calidad?</summary><p>Con personal calificado, procesos estandarizados y referencias técnicas internacionales. <a href="servicios.html#certificaciones">Consultar credenciales.</a></p></details>
      <details><summary>¿Qué los diferencia?</summary><p>Integramos diferentes disciplinas de ingeniería y ofrecemos atención personalizada desde el diseño hasta el soporte.</p></details>
      <details><summary>¿Qué beneficios puedo obtener?</summary><p>Conectividad, protección, eficiencia y soporte técnico para impulsar la continuidad y el crecimiento de tu empresa.</p></details>
      <details><summary>¿Cómo puedo contactar al equipo?</summary><p>Escríbenos a <a href="mailto:ventas@workcorpnicaragua.com">ventas@workcorpnicaragua.com</a> o llámanos al <a href="tel:+50558691157">+505 5869 1157</a>. <a href="contacto.html">Ver ubicación y WhatsApp.</a></p></details>
    </div>
  </div>
</section>
</div>'''+cta()
def showcase_case(c):
 sector,name,scope,img,page=c
 slug,focus,related,label=case_meta[img]
 source=f"assets/WorkCorp_Nicaragua_Presentacion_2025.pdf#page={page}"
 sizes={"000":(1260,765),"001":(1260,765),"002":(825,555),"003":(825,264),"005":(825,555)}
 w,h=sizes[img]
 photos=f'<img width="{w}" height="{h}" src="assets/projects/original/project-{img}.jpg" alt="{escape(name)} · fotografía del portafolio corporativo" loading="lazy" decoding="async">'
 if img=="003":
  photos='<div class="showcase-case-double"><img width="825" height="264" src="assets/projects/original/project-003.jpg" alt="Hospital Occidental de Managua, fotografía del portafolio" loading="lazy"><img width="825" height="276" src="assets/projects/original/project-004.jpg" alt="Hospital de Chinandega, fotografía del portafolio" loading="lazy"></div>'
 return f'<article class="showcase-case" id="{slug}"><a class="showcase-case-photo" href="{source}" target="_blank" rel="noopener" aria-label="Ver documentación de {escape(name)}">{photos}</a><div class="showcase-case-content"><h3>{escape(name)}</h3><p>{escape(scope)}</p><a class="showcase-related" href="{service_url(related)}">{escape(label)} {ARROW}</a><div class="showcase-case-actions"><a class="button" href="contacto.html?sector={("salud" if sector=="Salud" else "industria")}&amp;servicio={related}">Tengo un proyecto similar {ARROW}</a><a class="showcase-source" href="{source}" target="_blank" rel="noopener">Portafolio · pág. {page} {ARROW}</a></div></div></article>'
def showcase_projects():
 return ''.join(f'<section class="showcase-case-sector" id="{key}"><div class="wrap"><header class="showcase-sector-head"><h2>{title}</h2><span>{count} casos documentados</span></header><div class="showcase-case-list">{"".join(showcase_case(c) for c in cases if c[0]==title)}</div></div></section>' for key,title,count in [("industria","Industria",2),("salud","Salud",3)])
projects=f"""<div class="project-showcase"><section class="wrap showcase-intro"><div><p class="eyebrow">Experiencia WORKCORP Nicaragua</p><h1>Ingeniería en <em>proyectos reales.</em></h1></div><div class="showcase-intro-aside"><p>Infraestructura industrial y hospitalaria en Nicaragua, con alcance documentado en nuestro portafolio corporativo.</p><a class="text-link" href="assets/WorkCorp_Nicaragua_Presentacion_2025.pdf" target="_blank" rel="noopener">Ver portafolio corporativo {ARROW}</a></div></section><nav class="wrap showcase-project-nav" aria-label="Sectores de proyectos"><a href="#industria">Industria <span>2</span></a><a href="#salud">Salud <span>3</span></a></nav><div id="proyectos">{showcase_projects()}</div></div>{cta()}"""

Path('proyectos.html').write_text(layout('Proyectos industriales y hospitalarios de ingeniería','Experiencia documentada de WORKCORP Nicaragua en infraestructura industrial, centros de datos y sistemas hospitalarios.','proyectos.html',projects))
Path('nosotros.html').write_text(layout('Empresa de ingeniería tecnológica en Managua','WORKCORP Nicaragua: más de 15 años en infraestructura tecnológica, diseño, instalación y soporte. Conoce nuestros proyectos, trayectoria y cobertura nacional.','nosotros.html',about))
blog='<section class="wrap page-hero blog-hero"><p class="eyebrow">Blog corporativo</p><h1>Ideas para<br><em>tu operación.</em></h1><p>Perspectivas prácticas sobre la infraestructura y la tecnología que hacen avanzar a las empresas.</p></section><section class="wrap blog-section blog-index">'+article_list(True)+'</section>'+cta()
Path('blog.html').write_text(layout('Blog de ingeniería y tecnología empresarial','Guías de infraestructura tecnológica, continuidad energética, sistemas hospitalarios y seguridad electrónica para empresas en Nicaragua.','blog.html',blog))
for article in articles:
 v=visuals[article["service"]]
 sections=article["sections"]
 body=''.join(f'<section><h2>{escape(h)}</h2><p>{escape(t)}</p></section>' for h,t in sections[:2])
 remainder=''.join(f'<section><h2>{escape(h)}</h2><p>{escape(t)}</p></section>' for h,t in sections[2:])
 checks=''.join(f'<li>{icon("check")}<span>{escape(item)}</span></li>' for item in v["check"])
 related=''.join(f'<a class="article-row" href="{other["slug"]}"><div><p>{other["category"]}</p><h3>{other["title"]}</h3></div><span aria-hidden="true"><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a>' for other in articles if other is not article)
 content=f'''<article class="wrap editorial-article journal-article"><header class="article-hero journal-hero"><a class="text-link" href="blog.html"><svg class="arrow-icon arrow-back" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M19 12H5m7 7-7-7 7-7"/></svg> Volver al blog</a><p class="eyebrow">{article["category"]}</p><h1>{article["title"]}</h1><p class="article-deck">{article["intro"]}</p></header><figure class="journal-cover"><img src="assets/journal/{v["photo"]}" alt="{escape(v["alt"])} (imagen ilustrativa)" width="1024" height="510" fetchpriority="high"></figure><div class="journal-reading"><aside class="journal-aside"><div>{icon(v["icon"])}<p>{v["short"]}</p></div><a href="#panorama">El contexto</a><a href="#modelo">Cómo funciona</a><a href="#evaluacion">Qué evaluar</a><a href="{service_url(article["service"])}">Soluciones WORKCORP <svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></a></aside><div class="article-body"><div id="panorama">{body}</div><div id="modelo">{journal_diagram(v)}</div>{remainder}<section class="journal-checklist" id="evaluacion"><div class="check-head">{icon("clipboard")}<h2>Qué evaluar antes de comenzar</h2></div><ul>{checks}</ul></section><div class="article-next"><a class="button outline" href="{service_url(article["service"])}">Conoce nuestras soluciones <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></a></div></div></div></article><section class="wrap blog-section"><div class="section-heading"><h2>Sigue explorando.</h2></div><div class="article-list">{related}</div></section>{cta()}'''
 Path(article['slug']).write_text(layout(article['title'],article['intro'],'blog.html',content).replace('assets/hero-v4.webp','assets/journal/'+v['photo']).replace('property="og:type" content="website"','property="og:type" content="article"'))
options=''.join(f'<option value="{key}">{title}</option>' for key,title,*_ in services)
WHATSAPP='<svg class="whatsapp-mark" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M12.04 2a9.9 9.9 0 0 0-8.57 14.86L2 22l5.28-1.38A9.95 9.95 0 1 0 12.04 2Zm0 1.8a8.15 8.15 0 0 1 0 16.3 8.1 8.1 0 0 1-4.14-1.13l-.3-.18-3.14.82.84-3.06-.2-.32A8.15 8.15 0 0 1 12.04 3.8Zm-4.1 3.86c-.24 0-.52.08-.78.36-.26.28-1 1-1 2.43 0 1.44 1.04 2.83 1.19 3.03.14.2 2.05 3.29 5.14 4.48 2.57 1 3.09.79 3.65.74.56-.05 1.82-.75 2.08-1.48.26-.73.26-1.36.18-1.49-.07-.13-.26-.2-.55-.35l-2.1-1.01c-.28-.1-.48-.15-.68.15-.2.29-.78.98-.96 1.18-.18.2-.35.22-.64.08-.3-.15-1.22-.45-2.31-1.42-.85-.76-1.43-1.7-1.6-2-.17-.29-.02-.45.13-.6.13-.13.29-.35.44-.52.15-.18.2-.3.3-.5.1-.2.05-.38-.03-.53l-.96-2.32c-.24-.57-.49-.49-.68-.5h-.58Z"/></svg>'
contact=f'''<div class="contact-experience"><section class="wrap contact-grid contact-layout"><div class="contact-info"><p class="eyebrow">Contacto · WORKCORP Nicaragua</p><h1>Hablemos de <em>tu proyecto.</em></h1><p class="contact-lead">Un diagnóstico inicial gratuito para encontrar la solución que tu operación necesita.</p><div class="contact-quick"><h2>Escríbenos por WhatsApp</h2><div class="whatsapp-panel"><a class="button outline whatsapp-link" href="https://wa.me/50558691157" target="_blank" rel="noopener" aria-label="WhatsApp +505 5869 1157">{WHATSAPP}<span>+505 5869-1157</span>{ARROW}</a><a class="button outline whatsapp-link" href="https://wa.me/50586882988" target="_blank" rel="noopener" aria-label="WhatsApp +505 8688 2988">{WHATSAPP}<span>+505 8688-2988</span>{ARROW}</a></div></div><div class="diagnostic-steps"><h2>¿Qué incluye el diagnóstico?</h2><ol><li>Comprender tu necesidad.</li><li>Identificar oportunidades de mejora.</li><li>Recomendar una solución adecuada.</li></ol></div></div><form id="contact-form" method="post" action="/api/lead"><div class="lead-trap" aria-hidden="true"><label>Sitio web<input name="website" tabindex="-1" autocomplete="off"></label></div><h2>Solicita tu diagnóstico</h2><p class="form-intro">Cuéntanos qué necesitas. Nuestro equipo te orientará.</p><label>Nombre y empresa<input name="nombre" maxlength="120" required autocomplete="organization" placeholder="Tu nombre o empresa"></label><label>Correo electrónico<input type="email" name="email" maxlength="180" required autocomplete="email" placeholder="nombre@empresa.com"></label><label>Teléfono (opcional)<input type="tel" name="telefono" maxlength="40" autocomplete="tel" placeholder="+505"></label><label>Sector (opcional)<select name="sector"><option value="">Selecciona tu sector</option><option value="salud">Salud</option><option value="industria">Industria</option><option value="empresas">Empresas e instituciones</option><option value="otro">Otro</option></select></label><label>Solución de interés<select name="servicio"><option value="">Seleccione una solución</option>{options}<option value="otro">Otro / varios sistemas</option></select></label><label>¿Qué necesitas?<textarea name="mensaje" required maxlength="2000" rows="4" placeholder="Describe tu proyecto"></textarea></label><button type="submit" class="button">Solicitar diagnóstico <span><svg class="arrow-icon arrow-out" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17 17 7M7 7h10v10"/></svg></span></button><p id="form-status" role="status"></p><p class="form-note">Usaremos tus datos únicamente para atender tu solicitud. También puedes <a href="mailto:ventas@workcorpnicaragua.com">escribirnos directamente</a>.</p></form></section><section class="contact-details"><div class="wrap contact-details-grid"><div><h2>Correo y teléfono</h2><a href="mailto:ventas@workcorpnicaragua.com">ventas@workcorpnicaragua.com</a><a href="tel:+50558691157">+505 5869 1157</a></div><div><h2>Managua, Nicaragua</h2><p>De los semáforos de Lozelsa, 1 c. al norte, 1 c. al este, casa 466.</p><p>Proyectos en todo el país, según disponibilidad.</p></div></div></section></div>'''
Path('contacto.html').write_text(layout('Contacto y cotización en Managua','Solicita asesoría para proyectos de fibra óptica, data centers, energía o seguridad electrónica en Nicaragua. Contacta a nuestro equipo en Managua.','contacto.html',contact))
