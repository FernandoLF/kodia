"""Genera las 5 páginas HTML de KódIA con encabezado y pie compartidos.
Uso: python build_pages.py  ->  escribe los .html en frontend/
"""
from pathlib import Path

SITE_URL = "https://fernandolf.github.io/kodia"  # <- cambia por tu dominio cuando lo compres
EMAIL = "hola@tudominio.com"  # <- correo de contacto
GITHUB_URL = "https://github.com/FernandoLF"
FUNDADOR = "Fernando López"
PORTAFOLIO_URL = "https://fernandolf.github.io"
OUT = Path(__file__).parent / "frontend"

# (href, etiqueta, submenú)
NAV = [
    ("servicios.html", "Páginas web", [
        ("servicios.html#landing", "Landing page", "Una página · desde Q2,500"),
        ("servicios.html#sitios", "Sitio web", "5 páginas · desde Q4,500"),
        ("servicios.html#tienda", "Tienda en línea", "Catálogo y pagos · desde Q8,000"),
    ]),
    ("salones.html", "Software para salones", []),
    ("clinicas.html", "Software para clínicas", []),
    ("capacitacion.html", "Capacitación IA", []),
    ("contacto.html", "Contacto", []),
]

# Pie: todas las páginas, incluidas las que no van en el menú
FOOTER_NAV = [
    ("index.html", "Inicio"),
    ("servicios.html", "Páginas web"),
    ("salones.html", "Software para salones"),
    ("clinicas.html", "Software para clínicas"),
    ("capacitacion.html", "Capacitación IA"),
    ("proyectos.html", "Proyectos"),
    ("contacto.html", "Contacto"),
]

WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.2.6 4.4 1.7 6.3L3 29l7.3-1.9c1.8 1 3.8 1.5 5.8 1.5 7 0 12.7-5.6 12.7-12.6C28.8 8.6 23 3 16 3zm0 23.1c-1.9 0-3.7-.5-5.3-1.4l-.4-.2-4.3 1.1 1.2-4.2-.3-.4a10.3 10.3 0 0 1-1.6-5.5C5.3 9.9 10.1 5.2 16 5.2s10.6 4.7 10.6 10.5S21.8 26.1 16 26.1zm5.8-7.8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.3-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.7s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.7 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'


def nav_item(href: str, label: str, sub: list, active: str) -> str:
    current = ' aria-current="page"' if href == active else ""
    if not sub:
        return f'        <li><a href="{href}"{current}>{label}</a></li>'
    items = "\n".join(
        f'            <li><a href="{h}"><strong>{l}</strong><small>{d}</small></a></li>' for h, l, d in sub
    )
    return f"""        <li class="has-sub">
          <a href="{href}"{current}>{label}</a>
          <button class="sub-toggle" type="button" aria-expanded="false" aria-label="Ver paquetes de {label.lower()}">▾</button>
          <ul class="sub-menu">
{items}
          </ul>
        </li>"""


def header(active: str) -> str:
    links = "\n".join(nav_item(href, label, sub, active) for href, label, sub in NAV)
    return f"""  <a class="skip-link" href="#main">Saltar al contenido</a>
  <header class="site-header">
    <nav class="nav container" aria-label="Principal">
      <a class="logo" href="index.html" aria-label="KódIA, inicio">Kód<span>IA</span></a>
      <ul class="nav-links">
{links}
      </ul>
      <a class="btn btn--primary" href="contacto.html" data-open-assistant>Cotiza gratis</a>
      <button class="menu-toggle" aria-label="Abrir menú" aria-expanded="false">☰</button>
    </nav>
  </header>"""


FOOTER = f"""  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a class="logo" href="index.html">Kód<span>IA</span></a>
          <p style="margin-top:14px">Páginas web, software para negocios y capacitación en IA. Desde Guatemala para todo el mundo hispanohablante.</p>
        </div>
        <div>
          <h4>Navegación</h4>
          <ul>
            {"".join(f'<li><a href="{h}">{l}</a></li>' for h, l in FOOTER_NAV)}
          </ul>
        </div>
        <div>
          <h4>Contacto</h4>
          <ul>
            <li><a href="#" data-wa>WhatsApp</a></li>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><a href="{GITHUB_URL}" target="_blank" rel="noopener">GitHub</a></li>
            <li>Ciudad de Guatemala 🇬🇹</li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">© <span data-year></span> KódIA. Hecho a la medida, sin plantillas. · Fundada por <a href="{PORTAFOLIO_URL}" target="_blank" rel="noopener">{FUNDADOR}</a></div>
    </div>
  </footer>

  <a class="wa-float" href="#" data-wa aria-label="Escríbenos por WhatsApp">{WA_ICON}</a>
  <script src="js/main.js" defer></script>
</body>
</html>
"""


def head(file: str, title: str, description: str, extra: str = "") -> str:
    url = f"{SITE_URL}/{'' if file == 'index.html' else file}"
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <link rel="canonical" href="{url}" />
  <meta name="theme-color" content="#060d1f" />
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="es_LA" />
  <meta property="og:site_name" content="KódIA" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url" content="{url}" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='24' fill='%23060d1f'/><text x='50' y='68' font-size='58' text-anchor='middle' fill='%2322d3ee' font-family='Arial' font-weight='bold'>K</text></svg>" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Sora:wght@600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/styles.css" />
{extra}</head>
<body>
"""


CTA_BAND = """    <section class="section">
      <div class="container">
        <div class="cta-band reveal">
          <h2>¿Listo para que tu negocio <span class="gradient-text">destaque en internet</span>?</h2>
          <p class="lead" style="margin-inline:auto">Cuéntale tu proyecto a nuestro asistente con IA y recibe una orientación inicial en minutos. Sin compromiso.</p>
          <div class="btn-row" style="justify-content:center">
            <a class="btn btn--primary" href="#" data-open-assistant>✦ Cuéntame tu proyecto</a>
            <a class="btn btn--ghost" href="#" data-wa>Escríbenos por WhatsApp</a>
          </div>
        </div>
      </div>
    </section>
"""

SCHEMA = f"""  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "name": "KódIA",
    "description": "Landing pages, sitios web y tiendas en línea a la medida, software en la nube para salones de belleza y clínicas, y capacitación en IA.",
    "url": "{SITE_URL}",
    "areaServed": ["GT", "MX", "US", "CA", "ES", "CO", "AR", "CL", "PE", "SV", "HN", "CR", "PA"],
    "address": {{ "@type": "PostalAddress", "addressLocality": "Ciudad de Guatemala", "addressCountry": "GT" }},
    "knowsLanguage": "es",
    "serviceType": ["Landing pages", "Sitios web", "Tiendas en línea", "Software para salones de belleza", "Software para clínicas", "Capacitación en inteligencia artificial"]
  }}
  </script>
"""

# ------------------------------------------------------------------ PÁGINAS

INDEX = """  <main id="main">
    <section class="hero">
      <div class="container hero-grid">
        <div>
          <span class="eyebrow">✦ Desarrollo web + Inteligencia Artificial</span>
          <h1>Sitios web a la medida que <span class="gradient-text">trabajan por tu negocio</span></h1>
          <p class="lead">Diseñamos y programamos landing pages y sitios web rápidos, seguros y listos para Google. Sin plantillas, sin WordPress, y con la opción de integrar asistentes con IA que atienden a tus clientes 24/7.</p>
          <div class="btn-row">
            <a class="btn btn--primary" href="#" data-open-assistant>✦ Cuéntame tu proyecto</a>
            <a class="btn btn--ghost" href="servicios.html">Ver servicios</a>
          </div>
          <div class="hero-badges">
            <span>Código 100% a la medida</span>
            <span>Optimizado para Google</span>
            <span>Atención en español</span>
          </div>
        </div>
        <div class="hero-art" aria-hidden="true">
          <div class="hero-art__glow"></div>
          <div class="hero-art__tilt">
            <img class="hero-art__img" src="img/hero-ilustracion.webp" width="1000" height="898" alt="" fetchpriority="high" decoding="async" />
            <span class="hero-art__ping" style="--x:13.9%;--y:53.4%"></span>
            <span class="hero-art__ping" style="--x:89.8%;--y:57.3%;--d:1.2s"></span>
            <span class="hero-art__ping" style="--x:84%;--y:43.6%;--d:2.4s"></span>
            <span class="hero-art__ping hero-art__ping--ai" style="--x:92.8%;--y:28.6%;--d:.6s"></span>
            <span class="hero-art__spark" style="--x:6%;--y:18%"></span>
            <span class="hero-art__spark" style="--x:58%;--y:4%;--d:1.5s"></span>
            <span class="hero-art__spark" style="--x:97%;--y:78%;--d:.8s"></span>
            <span class="hero-art__spark" style="--x:30%;--y:92%;--d:2.2s"></span>
            <span class="hero-art__spark" style="--x:72%;--y:12%;--d:3s"></span>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Lo que hacemos</span>
          <h2>Todo lo que necesitas para <span class="gradient-text">crecer en internet</span></h2>
        </div>
        <div class="grid grid-4">
          <article class="card reveal">
            <div class="card__icon">🌐</div>
            <h3>Páginas web</h3>
            <p>Landing page, sitio web de 5 páginas o tienda en línea. Tres paquetes con precio claro desde el inicio.</p>
            <a href="servicios.html">Ver paquetes →</a>
          </article>
          <article class="card reveal">
            <div class="card__icon">💇</div>
            <h3>Software para salones</h3>
            <p>Agenda, clientes, cobros y comisiones en línea, con el logo y los colores de tu salón.</p>
            <a href="salones.html">Conocer más →</a>
          </article>
          <article class="card reveal">
            <div class="card__icon">🩺</div>
            <h3>Software para clínicas</h3>
            <p>Citas, pacientes y expediente clínico en la nube, con la imagen de tu clínica.</p>
            <a href="clinicas.html">Conocer más →</a>
          </article>
          <article class="card reveal">
            <div class="card__icon">🧠</div>
            <h3>Capacitación en IA</h3>
            <p>Aprende a usar la inteligencia artificial para ahorrar tiempo y vender más, con talleres prácticos y en español.</p>
            <a href="capacitacion.html">Conocer más →</a>
          </article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">¿Por qué KódIA?</span>
          <h2>A la medida le gana a la plantilla</h2>
          <p class="lead">Muchos sitios se arman con plantillas y plugins que los hacen lentos y difíciles de mantener. Nosotros programamos cada sitio desde cero, pensando en tu negocio.</p>
        </div>
        <div class="compare">
          <div class="card bad reveal">
            <h3>😩 Sitio con plantilla</h3>
            <ul>
              <li>Carga lenta por exceso de plugins</li>
              <li>Pagos recurrentes por complementos</li>
              <li>Actualizaciones que rompen el sitio</li>
              <li>Diseño parecido al de muchos otros</li>
            </ul>
          </div>
          <div class="card good reveal">
            <h3>✨ Sitio a la medida KódIA</h3>
            <ul>
              <li>Carga rápida: solo el código que necesitas</li>
              <li>Sin plugins que pagar mes a mes</li>
              <li>Más seguro y estable en el tiempo</li>
              <li>Diseño único y preparado para Google</li>
              <li>Listo para integrar IA y APIs</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">El plus que nadie más te da</span>
          <h2>Tu sitio, <span class="gradient-text">con inteligencia artificial</span></h2>
        </div>
        <div class="grid grid-3">
          <article class="card reveal">
            <div class="card__icon">💬</div>
            <h3>Asistente 24/7</h3>
            <p>Un chat con IA que responde dudas de tus clientes a cualquier hora, como el que ves en la esquina de esta página.</p>
          </article>
          <article class="card reveal">
            <div class="card__icon">📋</div>
            <h3>Clientes mejor filtrados</h3>
            <p>El asistente hace las preguntas clave y te entrega cada contacto con su necesidad ya resumida.</p>
          </article>
          <article class="card reveal">
            <div class="card__icon">🔌</div>
            <h3>Integraciones con APIs</h3>
            <p>Conectamos tu sitio con WhatsApp, formularios, calendarios y otros servicios que tu negocio ya usa.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Cómo trabajamos</span>
          <h2>De la idea a tu sitio publicado</h2>
        </div>
        <div class="grid grid-4 steps">
          <article class="card step reveal"><h3>Conversamos</h3><p>Nos cuentas tu negocio, tus clientes y tus objetivos.</p></article>
          <article class="card step reveal"><h3>Diseñamos</h3><p>Te mostramos una propuesta visual antes de programar.</p></article>
          <article class="card step reveal"><h3>Desarrollamos</h3><p>Programamos tu sitio a la medida, rápido y seguro.</p></article>
          <article class="card step reveal"><h3>Lanzamos</h3><p>Lo publicamos, lo optimizamos y te enseñamos a usarlo.</p></article>
        </div>
      </div>
    </section>

""" + CTA_BAND + "  </main>\n"

SERVICIOS = """  <main id="main">
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">Páginas web</span>
        <h1>Elige el paquete <span class="gradient-text">para tu negocio</span></h1>
        <p class="lead">Tres paquetes con precio claro desde el inicio. Todos programados a la medida, sin plantillas. El precio final depende del contenido y las funciones extra que necesites.</p>
      </div>
    </section>

    <section class="section" style="padding-top:20px">
      <div class="container grid grid-3 pricing">
        <article class="card plan reveal" id="landing">
          <div class="card__icon">🚀</div>
          <h2>Landing page</h2>
          <p class="plan__what">Una sola página enfocada en un objetivo: que te escriban, te compren o se registren.</p>
          <p class="plan__price"><small>desde</small> Q2,500 <small>pago único</small></p>
          <ul>
            <li>1 página con todas sus secciones</li>
            <li>Botón de WhatsApp y formulario de contacto</li>
            <li>Optimizada para celulares y para Google</li>
            <li>Ideal para anuncios en redes sociales</li>
          </ul>
          <p class="plan__time">⏱ Lista en 1 a 2 semanas</p>
          <a class="btn btn--ghost" href="#" data-wa="¡Hola KódIA! Me interesa el paquete Landing page.">Quiero mi landing</a>
        </article>
        <article class="card card--featured plan reveal" id="sitios">
          <span class="plan__badge">Más elegido</span>
          <div class="card__icon">🌐</div>
          <h2>Sitio web</h2>
          <p class="plan__what">Tu empresa completa en internet, con varias páginas y un diseño que refleja tu marca.</p>
          <p class="plan__price"><small>desde</small> Q4,500 <small>pago único</small></p>
          <ul>
            <li>Hasta 5 páginas: Inicio, Nosotros, Servicios, Galería y Contacto</li>
            <li>SEO técnico para aparecer en búsquedas</li>
            <li>Redes sociales, mapa y WhatsApp</li>
            <li>Opcional: asistente con IA</li>
          </ul>
          <p class="plan__time">⏱ Listo en 3 a 4 semanas</p>
          <a class="btn btn--primary" href="#" data-wa="¡Hola KódIA! Me interesa el paquete Sitio web.">Quiero mi sitio web</a>
        </article>
        <article class="card plan reveal" id="tienda">
          <div class="card__icon">🛒</div>
          <h2>Tienda en línea</h2>
          <p class="plan__what">Vende por internet las 24 horas: catálogo, carrito y pagos con tarjeta o pedido por WhatsApp.</p>
          <p class="plan__price"><small>desde</small> Q8,000 <small>pago único</small></p>
          <ul>
            <li>Todo lo del sitio web</li>
            <li>Catálogo con categorías y búsqueda</li>
            <li>Carrito, pagos en línea y pedidos por WhatsApp</li>
            <li>Panel para subir tus productos</li>
          </ul>
          <p class="plan__time">⏱ Lista en 5 a 8 semanas</p>
          <a class="btn btn--ghost" href="#" data-wa="¡Hola KódIA! Me interesa el paquete Tienda en línea.">Quiero mi tienda</a>
        </article>
      </div>
      <p class="container pricing-note reveal">Precios en quetzales. Dominio y hosting se cotizan aparte según tu proyecto. ¿Fuera de Guatemala? Te cotizamos en dólares.</p>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Incluido en cada proyecto</span>
          <h2>Lo que siempre recibes</h2>
        </div>
        <div class="grid grid-3">
          <article class="card reveal"><div class="card__icon">⚡</div><h3>Velocidad</h3><p>Código limpio y ligero para que tu sitio cargue rápido, incluso con señal móvil.</p></article>
          <article class="card reveal"><div class="card__icon">🔎</div><h3>SEO técnico</h3><p>Estructura, etiquetas y rendimiento pensados para que Google entienda tu sitio.</p></article>
          <article class="card reveal"><div class="card__icon">📱</div><h3>100% responsive</h3><p>Se ve y funciona perfecto en celulares, tablets y computadoras.</p></article>
          <article class="card reveal"><div class="card__icon">🔒</div><h3>Seguridad</h3><p>Sin plugins vulnerables y con certificado SSL para proteger a tus visitantes.</p></article>
          <article class="card reveal"><div class="card__icon">🎨</div><h3>Diseño único</h3><p>Una imagen que es solo tuya, alineada con tu marca y tus clientes.</p></article>
          <article class="card reveal"><div class="card__icon">🤝</div><h3>Acompañamiento</h3><p>Te explicamos cómo funciona tu sitio y te apoyamos después del lanzamiento.</p></article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container" style="max-width:820px">
        <div class="section-head center reveal">
          <span class="eyebrow">Preguntas frecuentes</span>
          <h2>Resolvemos tus dudas</h2>
        </div>
        <div class="faq reveal">
          <details><summary>¿Cuánto cuesta un sitio web?</summary><p>La landing page empieza en Q2,500, el sitio web de 5 páginas en Q4,500 y la tienda en línea en Q8,000. El precio final depende del contenido y las funciones extra; te enviamos la cotización exacta sin compromiso.</p></details>
          <details><summary>¿Cuál es la diferencia entre landing page y sitio web?</summary><p>La landing page es una sola página con un objetivo, por ejemplo captar clientes de un anuncio. El sitio web tiene varias páginas (inicio, nosotros, servicios, contacto) y presenta a tu empresa completa.</p></details>
          <details><summary>¿Cuánto tiempo tarda?</summary><p>Una landing page, de 1 a 2 semanas; un sitio web, de 3 a 4; una tienda en línea, de 5 a 8. Te damos fechas claras desde el inicio.</p></details>
          <details><summary>¿Trabajan con clientes fuera de Guatemala?</summary><p>¡Sí! Trabajamos de forma remota con clientes de Latinoamérica, Estados Unidos, Canadá y España.</p></details>
          <details><summary>¿Puedo renovar el sitio que ya tengo?</summary><p>Claro. Analizamos tu sitio actual y lo reconstruimos para que sea más rápido, moderno y fácil de encontrar.</p></details>
          <details><summary>¿Qué es el asistente con IA?</summary><p>Es un chat inteligente que responde preguntas de tus clientes y te los envía con su necesidad resumida. Puedes probar uno en la esquina inferior derecha de esta página.</p></details>
        </div>
      </div>
    </section>

""" + CTA_BAND + "  </main>\n"

CAPACITACION = """  <main id="main">
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">Capacitación en IA</span>
        <h1>Aprende a usar la IA <span class="gradient-text">a tu favor</span></h1>
        <p class="lead">Talleres prácticos y en español para personas y empresas que quieren ahorrar tiempo, trabajar mejor y vender más con inteligencia artificial. Sin tecnicismos.</p>
        <div class="btn-row" style="justify-content:center">
          <a class="btn btn--primary" href="#" data-open-assistant>✦ Quiero capacitarme</a>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:20px">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Formatos</span>
          <h2>Elige cómo aprender</h2>
        </div>
        <div class="grid grid-3">
          <article class="card reveal">
            <div class="card__icon">👤</div>
            <h3>Personal</h3>
            <p>Sesiones uno a uno, adaptadas a tu trabajo y a tu ritmo.</p>
            <ul><li>Plan según tus objetivos</li><li>Ejercicios con tus tareas reales</li><li>En línea</li></ul>
          </article>
          <article class="card card--featured reveal">
            <div class="card__icon">🏢</div>
            <h3>Empresas y equipos</h3>
            <p>Talleres para que tu equipo use la IA en su día a día de forma segura y efectiva.</p>
            <ul><li>Casos de uso de tu industria</li><li>Buenas prácticas y privacidad</li><li>En línea o presencial en Guatemala</li></ul>
          </article>
          <article class="card reveal">
            <div class="card__icon">🚀</div>
            <h3>Emprendedores</h3>
            <p>Usa la IA para crear contenido, atender clientes y organizar tu negocio.</p>
            <ul><li>Herramientas gratuitas y de pago</li><li>Plantillas listas para usar</li><li>Grupos reducidos</li></ul>
          </article>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Temario base</span>
          <h2>Lo que vas a dominar</h2>
        </div>
        <div class="grid grid-4">
          <article class="card reveal"><h3>1. Fundamentos</h3><p>Qué es la IA, cómo funciona un modelo de lenguaje y qué puede (y no puede) hacer.</p></article>
          <article class="card reveal"><h3>2. Prompts efectivos</h3><p>Cómo pedirle a la IA exactamente lo que necesitas, con contexto y ejemplos.</p></article>
          <article class="card reveal"><h3>3. IA en tu trabajo</h3><p>Correos, documentos, análisis de datos y presentaciones en minutos.</p></article>
          <article class="card reveal"><h3>4. Automatiza</h3><p>Asistentes, conexiones con tus apps y tareas que se hacen solas.</p></article>
        </div>
      </div>
    </section>

""" + CTA_BAND + "  </main>\n"

PROYECTOS = """  <main id="main">
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">Proyectos</span>
        <h1>Así podría verse <span class="gradient-text">tu próximo sitio</span></h1>
        <p class="lead">Estos son proyectos de demostración creados por KódIA para mostrar lo que podemos construir para distintos tipos de negocio.</p>
      </div>
    </section>

    <section class="section" style="padding-top:20px">
      <div class="container grid grid-3">
        <article class="card demo-card reveal">
          <div class="demo-card__preview demo-card__preview--clinic"><span class="tag">Proyecto demo</span>🩺</div>
          <div class="demo-card__body">
            <h3>Clínica médica</h3>
            <p>Sitio informativo con especialidades, médicos y un asistente con IA que orienta al paciente y lo dirige a agendar su cita.</p>
            <div class="chips"><span class="chip">Sitio informativo</span><span class="chip">Asistente IA</span><span class="chip">SEO local</span></div>
          </div>
        </article>
        <article class="card demo-card reveal">
          <div class="demo-card__preview demo-card__preview--hardware"><span class="tag">Proyecto demo</span>🔧</div>
          <div class="demo-card__body">
            <h3>Ferretería</h3>
            <p>Landing page con catálogo destacado, promociones del mes y pedidos rápidos por WhatsApp.</p>
            <div class="chips"><span class="chip">Landing page</span><span class="chip">WhatsApp</span><span class="chip">Catálogo</span></div>
          </div>
        </article>
        <article class="card demo-card reveal">
          <div class="demo-card__preview demo-card__preview--startup"><span class="tag">Proyecto demo</span>✨</div>
          <div class="demo-card__body">
            <h3>Emprendimiento</h3>
            <p>Landing para lanzar un producto nuevo, con lista de espera e integración con redes sociales.</p>
            <div class="chips"><span class="chip">Landing page</span><span class="chip">Formulario</span><span class="chip">API</span></div>
          </div>
        </article>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container center reveal">
        <span class="eyebrow">Código abierto</span>
        <h2>Conoce nuestro trabajo técnico</h2>
        <p class="lead">Revisa nuestros proyectos y experiencia en desarrollo de software, APIs y bases de datos.</p>
        <div class="btn-row"><a class="btn btn--ghost" href="%%GITHUB_URL%%" target="_blank" rel="noopener">Ver GitHub →</a><a class="btn btn--ghost" href="%%PORTAFOLIO_URL%%" target="_blank" rel="noopener">Conoce a %%FUNDADOR%% →</a></div>
      </div>
    </section>

""" + CTA_BAND + "  </main>\n"

CONTACTO = """  <main id="main">
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">Contacto</span>
        <h1>Hablemos de <span class="gradient-text">tu proyecto</span></h1>
        <p class="lead">Elige la forma que prefieras. Respondemos en menos de 24 horas.</p>
      </div>
    </section>

    <section class="section" style="padding-top:20px">
      <div class="container grid grid-2" style="align-items:start">
        <div class="grid contact-options">
          <a class="card reveal" href="#" data-open-assistant style="text-decoration:none">
            <div class="card__icon">✦</div>
            <div><h3 style="color:var(--text)">Asistente con IA <small class="chip" style="margin-left:6px">Recomendado</small></h3><p>Cuéntale tu proyecto y recibe una orientación inicial en minutos. Después te pasa con nosotros con todo resumido.</p></div>
          </a>
          <a class="card reveal" href="#" data-wa style="text-decoration:none">
            <div class="card__icon">💬</div>
            <div><h3 style="color:var(--text)">WhatsApp</h3><p>Escríbenos directamente y conversemos.</p></div>
          </a>
          <a class="card reveal" href="mailto:%%EMAIL%%" style="text-decoration:none">
            <div class="card__icon">✉️</div>
            <div><h3 style="color:var(--text)">Correo</h3><p>%%EMAIL%%</p></div>
          </a>
        </div>

        <form class="card form reveal" id="contact-form" novalidate>
          <h2 style="font-size:1.5rem">Envíanos un mensaje</h2>
          <div class="form-row">
            <div class="field"><label for="nombre">Nombre</label><input id="nombre" name="nombre" required autocomplete="name" /></div>
            <div class="field"><label for="email">Correo</label><input id="email" name="email" type="email" required autocomplete="email" /></div>
          </div>
          <div class="form-row">
            <div class="field"><label for="pais">País</label><input id="pais" name="pais" autocomplete="country-name" /></div>
            <div class="field">
              <label for="servicio">Servicio</label>
              <select id="servicio" name="servicio">
                <option>Landing page</option>
                <option>Sitio web</option>
                <option>Tienda en línea</option>
                <option>Renovar mi sitio actual</option>
                <option>Software para salones</option>
                <option>Software para clínicas</option>
                <option>Capacitación en IA</option>
                <option>Otro</option>
              </select>
            </div>
          </div>
          <div class="field"><label for="mensaje">Cuéntanos tu proyecto</label><textarea id="mensaje" name="mensaje" required></textarea></div>
          <input class="hp" type="text" name="empresa_web" tabindex="-1" autocomplete="off" aria-hidden="true" />
          <button class="btn btn--primary" type="submit">Enviar mensaje</button>
          <p class="form-status" role="status"></p>
        </form>
      </div>
    </section>
  </main>
"""

def software_page(eyebrow, h1a, h1b, lead, icon_hero, modulos, extra_title, extras, precio, precio_nota, wa):
    mods = "\n".join(
        f'          <article class="card reveal"><div class="card__icon">{i}</div><h3>{t}</h3><p>{d}</p></article>'
        for i, t, d in modulos
    )
    ext = "\n".join(f"            <li>{e}</li>" for e in extras)
    return f"""  <main id="main">
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">{eyebrow} · <span class="soon">Próximamente</span></span>
        <h1>{h1a} <span class="gradient-text">{h1b}</span></h1>
        <p class="lead">{lead}</p>
        <div class="btn-row" style="justify-content:center">
          <a class="btn btn--primary" href="#" data-wa="{wa}">Quiero ser de los primeros</a>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:20px">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Tu marca, nuestro sistema</span>
          <h2>Se siente <span class="gradient-text">hecho para ti</span></h2>
          <p class="lead">Nos das tu logo, tus colores y tu eslogan, y el sistema aparece con tu imagen: en la pantalla de inicio de sesión, en el menú y en los mensajes a tus clientes.</p>
        </div>
        <div class="brand-steps reveal">
          <div class="brand-step"><span>🖼️</span><strong>Tu logo</strong></div>
          <div class="brand-step__arrow">+</div>
          <div class="brand-step"><span>🎨</span><strong>Tus colores</strong></div>
          <div class="brand-step__arrow">+</div>
          <div class="brand-step"><span>💬</span><strong>Tu eslogan</strong></div>
          <div class="brand-step__arrow">=</div>
          <div class="brand-step brand-step--result"><span>{icon_hero}</span><strong>Tu sistema</strong></div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Módulos</span>
          <h2>Todo tu negocio <span class="gradient-text">en un solo lugar</span></h2>
        </div>
        <div class="grid grid-3">
{mods}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container grid grid-2" style="align-items:start">
        <article class="card reveal">
          <div class="card__icon">☁️</div>
          <h3>{extra_title}</h3>
          <ul>
{ext}
          </ul>
        </article>
        <article class="card card--featured plan reveal">
          <div class="card__icon">💳</div>
          <h3>Precio</h3>
          <p class="plan__price">{precio}</p>
          <p>{precio_nota}</p>
          <a class="btn btn--primary" href="#" data-wa="{wa}">Quiero una demostración</a>
        </article>
      </div>
    </section>

""" + CTA_BAND + "  </main>\n"


SALONES = software_page(
    "Software para salones", "Tu salón organizado,", "con tu propia marca",
    "Un sistema en línea para salones de belleza, barberías y spas: agenda, clientes, cobros y comisiones. Entras desde la computadora o el celular, con el logo y los colores de tu salón.",
    "💇",
    [
        ("📅", "Agenda y citas", "Citas por estilista y por servicio, sin choques de horario."),
        ("📲", "Recordatorios por WhatsApp", "Tus clientes reciben un aviso antes de su cita y faltan menos."),
        ("👥", "Clientes", "Historial de cada cliente: servicios, fechas y preferencias."),
        ("💵", "Caja y cobros", "Registra pagos y cierra el día sin cuadernos."),
        ("✂️", "Comisiones", "Calcula lo que le toca a cada estilista, automáticamente."),
        ("📊", "Reportes con IA", "Ventas, horas más ocupadas y clientes que dejaron de venir."),
    ],
    "En la nube, siempre disponible",
    [
        "Tus datos guardados en la nube con respaldo diario",
        "Entras desde cualquier computadora o celular",
        "Si se va el internet, sigues trabajando y se sincroniza al volver",
        "Usuarios con permisos: dueño, recepción y estilistas",
    ],
    "desde Q250 <small>al mes por sucursal</small>",
    "Precio especial para los primeros salones que se unan. Incluye actualizaciones y soporte.",
    "¡Hola KódIA! Me interesa el software para salones.",
)

CLINICAS = software_page(
    "Software para clínicas", "Tu clínica en orden,", "con tu propia marca",
    "Un sistema en línea para clínicas médicas, dentales y de estética: citas, pacientes y expediente clínico. Entras desde la computadora o el celular, con el logo y los colores de tu clínica.",
    "🩺",
    [
        ("📅", "Agenda médica", "Citas por médico y por consultorio, con confirmación del paciente."),
        ("📲", "Recordatorios por WhatsApp", "El paciente recibe un aviso antes de su cita y se reducen las ausencias."),
        ("📁", "Expediente clínico", "Antecedentes, consultas, diagnósticos y archivos de cada paciente."),
        ("💊", "Recetas", "Recetas con el membrete de tu clínica, listas para imprimir o enviar."),
        ("💵", "Cobros", "Registra pagos por consulta y cierra el día con su reporte."),
        ("📊", "Reportes con IA", "Pacientes atendidos, ingresos y tendencias para planificar."),
    ],
    "En la nube y con tus datos protegidos",
    [
        "Expedientes guardados en la nube con respaldo diario",
        "Acceso con usuario y contraseña, con permisos por rol",
        "Cada médico ve solo lo que le corresponde",
        "Entras desde cualquier computadora o celular",
    ],
    "A cotizar",
    "Depende del número de médicos y consultorios. Escríbenos y te preparamos una propuesta.",
    "¡Hola KódIA! Me interesa el software para clínicas.",
)

PAGES = [
    ("index.html", "KódIA | Sitios web a la medida con inteligencia artificial",
     "Landing pages y sitios web a la medida, rápidos, seguros y optimizados para Google, con asistentes de IA. Desde Guatemala para todo el mundo hispanohablante.",
     INDEX, SCHEMA),
    ("servicios.html", "Páginas web: landing page, sitio web y tienda en línea | KódIA",
     "Paquetes de páginas web a la medida en Guatemala: landing page desde Q2,500, sitio web de 5 páginas desde Q4,500 y tienda en línea desde Q8,000.",
     SERVICIOS, ""),
    ("salones.html", "Software para salones de belleza | KódIA",
     "Sistema en línea para salones de belleza, barberías y spas: agenda, recordatorios por WhatsApp, clientes, cobros y comisiones, con la marca de tu salón.",
     SALONES, ""),
    ("clinicas.html", "Software para clínicas | KódIA",
     "Sistema en línea para clínicas: citas, recordatorios por WhatsApp, expediente clínico, recetas y cobros, con la marca de tu clínica.",
     CLINICAS, ""),
    ("capacitacion.html", "Capacitación en inteligencia artificial | KódIA",
     "Talleres prácticos de IA en español para personas, emprendedores y empresas. Aprende a usar la inteligencia artificial para trabajar mejor y vender más.",
     CAPACITACION, ""),
    ("proyectos.html", "Proyectos y demos | KódIA",
     "Proyectos de demostración de KódIA: sitios web para clínicas, ferreterías y emprendimientos con asistentes de IA.",
     PROYECTOS, ""),
    ("contacto.html", "Contacto | KódIA",
     "Cuéntanos tu proyecto por nuestro asistente con IA, WhatsApp o correo. Respondemos en menos de 24 horas.",
     CONTACTO, ""),
]

if __name__ == "__main__":
    for file, title, desc, body, extra in PAGES:
        html = head(file, title, desc, extra) + header(file) + "\n\n" + body + "\n" + FOOTER
        for clave, valor in {"EMAIL": EMAIL, "GITHUB_URL": GITHUB_URL, "PORTAFOLIO_URL": PORTAFOLIO_URL, "FUNDADOR": FUNDADOR}.items():
            html = html.replace(f"%%{clave}%%", valor)
        (OUT / file).write_text(html, encoding="utf-8", newline="\n")
        print("OK", file)

    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    urls = "\n".join(
        f"  <url><loc>{SITE_URL}/{'' if f == 'index.html' else f}</loc></url>" for f, *_ in PAGES
    )
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8",
    )
    print("OK robots.txt, sitemap.xml")
