import os, json
OUT = "/mnt/project-files/vanproseg-web-v3/"
META = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "geo/mapmeta.json")))

FONTS = "https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=IBM+Plex+Sans:wght@400;500;600&display=swap"

def head(title, desc, page, wa=None):
    wa_attr = f' data-wa="{wa}"' if wa else ""
    return f"""<!doctype html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#070D18">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="assets/img/logo.png">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css?v=5">
<script>document.documentElement.classList.add('js')</script>
</head>
<body data-page="{page}"{wa_attr}>
<header id="site-header"></header>
<main>
"""

TAIL = """</main>
<footer id="site-footer"></footer>
<script src="assets/js/config.js?v=5"></script>
<script src="assets/js/main.js?v=5"></script>
</body>
</html>
"""

def btn(text, href="contacto.html#cotizar", cls="", icon="arrow", extra=""):
    return f'<a class="btn {cls}" href="{href}" data-chip="{icon}"{extra}>{text}</a>'

def wa_btn(text="WhatsApp", cls="btn-line", msg=""):
    return f'<a class="btn {cls}" data-wa-link="{msg}" href="#" data-chip="whatsapp">{text}</a>'

def marquee(items, dark=False, rev=False):
    span = "".join(f"<span>{i}</span>" for i in items)
    return f'<div class="marquee{" dark" if dark else ""}"{" data-dir=\"r\"" if rev else ""} aria-hidden="true"><div class="track">{span}{span}{span}{span}</div></div>'

def faq(items):
    return '<div class="faq">' + "".join(
        f'<details class="rv"><summary><span class="mono">{i+1:02d}</span><span>{q}</span><span class="pm"><i data-icon="plus"></i></span></summary><div class="ans"><p>{a}</p></div></details>'
        for i, (q, a) in enumerate(items)) + "</div>"

def ph(name, alt, cls=""):
    lazy = '' if "tall" in cls else ' loading="lazy"'
    return f'<figure class="ph {cls}"><img src="assets/img/fotos/{name}.jpg" alt="{alt}"{lazy} width="1600" height="1000"></figure>'

def phero(crumb, tag, title, lead, buttons=True, extra="", img=None):
    b = f'<div class="btn-row rv" style="--d:220ms">{btn("Solicitar cotización", icon="clipboard")}{wa_btn()}</div>' if buttons else ""
    media = f'<div class="phero-media rv" style="--d:200ms">{ph(img[0], img[1])}</div>' if img else ""
    return f"""<section class="phero{' has-media' if img else ''}">
  <canvas class="topo" aria-hidden="true"></canvas>
  <div class="wrap">
   <div class="phero-copy">
    <nav class="crumb mono rv" aria-label="Ruta"><a href="index.html">Inicio</a><span>/</span><span>{crumb}</span></nav>
    <span class="tag rv">{tag}</span>
    <h1 class="display d-lg rv" style="--d:80ms;margin-top:18px">{title}</h1>
    <p class="lead rv" style="--d:160ms">{lead}</p>
    {b}{extra}
   </div>
   {media}
  </div>
</section>"""

def quote_form(light=False):
    return """<form class="panel rv" data-steps data-title="Solicitud de cotización" novalidate style="--d:120ms">
  <div class="f-body">
    <div class="panel-top"><span class="tag">Cotización</span><span class="mono c-mist" data-step-label>Paso 1/3</span></div>
    <h3>Cuéntanos qué necesitas</h3>
    <p class="sub">Sin compromiso. Respuesta en menos de 24 horas.</p>
    <div class="steps-bar" aria-hidden="true"><span></span><span></span><span></span></div>

    <div class="fstep">
      <span class="q">¿Qué servicio buscas?</span>
      <div class="opts" role="radiogroup" aria-label="Servicio">
        <div class="opt"><input type="radio" id="s1" name="servicio" value="Guardias de seguridad" data-key="guardias" data-label="Servicio" required><label for="s1"><i data-icon="guard"></i>Guardias</label></div>
        <div class="opt"><input type="radio" id="s2" name="servicio" value="Escoltas" data-key="escoltas" data-label="Servicio"><label for="s2"><i data-icon="car"></i>Escoltas</label></div>
        <div class="opt"><input type="radio" id="s3" name="servicio" value="Custodia de mercancía" data-key="custodios" data-label="Servicio"><label for="s3"><i data-icon="truck"></i>Custodia</label></div>
        <div class="opt"><input type="radio" id="s4" name="servicio" value="Asesoría (no estoy seguro)" data-key="asesoria" data-label="Servicio"><label for="s4"><i data-icon="question"></i>Asesoría</label></div>
      </div>
    </div>

    <div class="fstep">
      <span class="q">Detalles del servicio</span>
      <div class="fields two">
        <div class="field"><label for="q-sector">Lugar o actividad</label>
          <select id="q-sector" data-label="Sector" required><option value="">Selecciona</option><option>Corporativo / oficinas</option><option>Industria / bodega</option><option>Residencial / condominio</option><option>Comercio / plaza</option><option>Evento</option><option>Transporte de mercancía</option><option>Protección personal</option><option>Otro</option></select></div>
        <div class="field"><label for="q-loc">Estado y municipio</label><input id="q-loc" data-label="Ubicación" placeholder="Naucalpan, Edomex" required></div>
        <div class="field"><label for="q-n">Elementos (aprox.)</label><input id="q-n" type="number" min="1" inputmode="numeric" data-label="Elementos" placeholder="4"></div>
        <div class="field"><label for="q-turno">Horario</label><select id="q-turno" data-label="Horario"><option value="">Selecciona</option><option>Turno 12 horas</option><option>Turno 24 horas</option><option>24/7 permanente</option><option>Por evento o traslado</option></select></div>
        <div class="field"><label for="q-fecha">Inicio</label><select id="q-fecha" data-label="Inicio"><option value="">Selecciona</option><option>Lo antes posible</option><option>Esta semana</option><option>Este mes</option><option>Solo estoy cotizando</option></select></div>
      </div>
    </div>

    <div class="fstep">
      <span class="q">¿Cómo te contactamos?</span>
      <div class="fields two">
        <div class="field"><label for="q-nom">Nombre</label><input id="q-nom" data-label="Nombre" autocomplete="name" required></div>
        <div class="field"><label for="q-emp">Empresa (opcional)</label><input id="q-emp" data-label="Empresa" autocomplete="organization"></div>
        <div class="field"><label for="q-tel">Teléfono</label><input id="q-tel" type="tel" data-label="Teléfono" autocomplete="tel" inputmode="tel" required></div>
        <div class="field"><label for="q-mail">Correo (opcional)</label><input id="q-mail" type="email" data-label="Correo" autocomplete="email"></div>
      </div>
      <div class="fields" style="margin-top:14px"><div class="field"><label for="q-com">Comentarios</label><textarea id="q-com" data-label="Comentarios" placeholder="Horarios, riesgos detectados, fechas…"></textarea></div></div>
      <label class="consent"><input type="checkbox" id="q-ok" required><span>Acepto el <a href="aviso-de-privacidad.html" target="_blank">aviso de privacidad</a>.</span></label>
    </div>

    <p class="f-err" role="alert"></p>
    <div class="f-nav">
      <button type="button" class="btn btn-line back" data-prev>Atrás</button>
      <button type="button" class="btn" data-next data-chip="arrow">Continuar</button>
      <a class="btn btn-wa" data-submit="wa" href="#" target="_blank" rel="noopener" data-chip="whatsapp">Enviar por WhatsApp</a>
      <a class="btn btn-line" data-submit="mail" href="#" data-chip="mail">Enviar por correo</a>
    </div>
  </div>
  <div class="f-done">
    <div class="ok"><i data-icon="check"></i></div>
    <h3>Solicitud lista</h3>
    <p class="sub">Si no se abrió WhatsApp o tu correo, llámanos directo y con gusto te atendemos.</p>
    <div class="btn-row" style="margin-top:20px"><a class="btn" data-tel href="#" data-chip="phone">Llamar</a><button type="button" class="btn btn-line btn-plain" data-again>Nueva solicitud</button></div>
  </div>
</form>"""

def channels():
    return """<div class="channels">
  <a class="channel" data-tel href="#"><span class="ic"><i data-icon="phone"></i></span><span><span class="mono">Central telefónica</span><strong data-text="telefono"></strong></span><span class="arr"><i data-icon="arrow"></i></span></a>
  <a class="channel" data-wa-link href="#"><span class="ic"><i data-icon="whatsapp"></i></span><span><span class="mono">WhatsApp</span><strong>Respuesta rápida</strong></span><span class="arr"><i data-icon="arrow"></i></span></a>
  <a class="channel" data-mail href="#"><span class="ic"><i data-icon="mail"></i></span><span><span class="mono">Correo</span><strong data-text="correo"></strong></span><span class="arr"><i data-icon="arrow"></i></span></a>
</div>"""

def cta_band():
    return f"""<section class="recruit cta dark">
  <span class="bg-word" aria-hidden="true">Cotiza</span>
  <div class="wrap recruit-grid">
    <div class="rv"><span class="tag">Siguiente paso</span><h2 class="display d-lg" style="margin:18px 0 20px">Hablemos de <span class="soft">tu</span> <span class="sig">seguridad</span></h2>
    <p>Te enviamos una propuesta clara: elementos, horarios, equipo y costo.</p></div>
    <div class="btn-row rv" style="--d:150ms">{btn("Solicitar cotización", icon="clipboard")}{wa_btn()}</div>
  </div>
</section>"""

def write(name, html):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(html)

# ---------- mapa ----------
c = META["cities"]; W, H = META["W"], META["H"]
def arc(a, b, bend=0.18):
    (x1, y1), (x2, y2) = c[a], c[b]
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    return f'<path class="route" d="M{x1},{y1} Q{mx - dy * bend:.1f},{my + dx * bend:.1f} {x2},{y2}"/>'
routes = "".join(arc("base", t) for t in ["qro", "gdl", "mty", "ver", "mer"])
labels = {"qro": ("Querétaro", 12, -10), "gdl": ("Guadalajara", -118, -12), "mty": ("Monterrey", 12, -8), "ver": ("Veracruz", 12, 4), "mer": ("Mérida", -20, -16)}
cities = "".join(f'<circle class="city" cx="{c[k][0]}" cy="{c[k][1]}" r="5"/><text class="lbl" x="{c[k][0]+dx}" y="{c[k][1]+dy}">{n}</text>' for k, (n, dx, dy) in labels.items())
bx, by = c["base"]
MAP = f"""<div class="map rv" role="img" aria-label="Mapa de México con rutas desde la base en el Estado de México hacia Querétaro, Guadalajara, Monterrey, Veracruz, Puebla y Mérida">
  <img src="assets/img/mapa-mx.svg" alt="">
  <svg viewBox="0 0 {W} {H}" aria-hidden="true">{routes}{cities}
    <circle class="base-ring" cx="{bx}" cy="{by}" r="12"/><circle cx="{bx}" cy="{by}" r="8" fill="#E4B41C"/>
    <text class="lbl b" x="{bx-150}" y="{by+34}">BASE · EDOMEX</text></svg>
</div>"""

# ======================= INICIO =======================
index = head("VANPROSEG | Seguridad privada: guardias, escoltas y custodia",
             "Seguridad privada en México: guardias, escoltas y custodia de mercancía con personal evaluado y supervisión 24/7. Base en el Estado de México.",
             "inicio") + f"""
<section class="hero">
  <canvas class="topo" aria-hidden="true"></canvas>
  <div class="wrap" style="display:flex;flex-direction:column;flex:1">
    <div class="hero-body">
      <div class="hero-copy">
        <span class="tag rv">Seguridad privada · Cobertura nacional</span>
        <h1 class="display d-xl"><span class="ln"><span>Seguridad privada</span></span><span class="ln"><span>que te da <span class="sig">tranquilidad</span></span></span></h1>
        <p class="lead rv" style="--d:300ms">Guardias, escoltas y custodia de mercancía con personal evaluado y supervisión las 24 horas.</p>
        <div class="btn-row rv" style="--d:380ms">{btn("Solicitar cotización", icon="clipboard")}{wa_btn()}</div>
      </div>
      <div class="hero-media rv" style="--d:250ms">
        {ph("inicio", "Escolta de VANPROSEG en la entrada de un edificio corporativo", "tall")}
        <div class="hero-badge"><i data-icon="shield-check"></i><div><b>Personal evaluado</b><small>Supervisión 24/7</small></div></div>
      </div>
    </div>
    <nav class="hero-services rv" style="--d:460ms" aria-label="Servicios">
      <a href="guardias.html"><i data-icon="guard" class="hs-ic"></i><span><b>Guardias</b><small>Vigilancia fija y rondines</small></span><i data-icon="arrow" class="hs-go"></i></a>
      <a href="escoltas.html"><i data-icon="car" class="hs-ic"></i><span><b>Escoltas</b><small>Protección personal</small></span><i data-icon="arrow" class="hs-go"></i></a>
      <a href="custodios.html"><i data-icon="truck" class="hs-ic"></i><span><b>Custodia</b><small>Mercancía en carretera</small></span><i data-icon="arrow" class="hs-go"></i></a>
    </nav>
  </div>
</section>

<section class="sec alt" id="servicios">
  <div class="wrap">
    <div class="sec-head"><span class="tag rv">Servicios</span><h2 class="display d-lg rv">Elige el servicio que necesitas</h2></div>
    <div class="stack">
      <article class="svc" style="--i:0">
        {ph("guardias", "Guardia en el acceso de un edificio")}
        <div class="svc-body">
          <h3 class="display d-md">Guardias de seguridad</h3>
          <p>Vigilancia fija y rondines para empresas, industrias, comercios y residenciales.</p>
          <ul class="feat"><li><i data-icon="check"></i><span>Turnos de 12 h, 24 h o 24/7</span></li><li><i data-icon="check"></i><span>Control de accesos y bitácora diaria</span></li><li><i data-icon="check"></i><span>Supervisión en campo</span></li></ul>
          <div class="btn-row">{btn("Ver servicio", "guardias.html")}{btn("Cotizar", "contacto.html?servicio=guardias#cotizar", "btn-line", "clipboard")}</div>
        </div>
      </article>
      <article class="svc" style="--i:1">
        {ph("escoltas", "Escolta junto a una camioneta")}
        <div class="svc-body">
          <h3 class="display d-md">Escoltas</h3>
          <p>Protección para ejecutivos y familias, a pie o en vehículo, con total discreción.</p>
          <ul class="feat"><li><i data-icon="check"></i><span>A pie o en vehículo</span></li><li><i data-icon="check"></i><span>Análisis de rutas antes de salir</span></li><li><i data-icon="check"></i><span>Por evento, por día o permanente</span></li></ul>
          <div class="btn-row">{btn("Ver servicio", "escoltas.html")}{btn("Cotizar", "contacto.html?servicio=escoltas#cotizar", "btn-line", "clipboard")}</div>
        </div>
      </article>
      <article class="svc" style="--i:2">
        {ph("custodia", "Custodia de un tractocamión en carretera")}
        <div class="svc-body">
          <h3 class="display d-md">Custodia de mercancía</h3>
          <p>Acompañamos tus unidades de carga en carretera, de origen a destino.</p>
          <ul class="feat"><li><i data-icon="check"></i><span>Cobertura en corredores nacionales</span></li><li><i data-icon="check"></i><span>Monitoreo durante todo el trayecto</span></li><li><i data-icon="check"></i><span>Reporte al entregar</span></li></ul>
          <div class="btn-row">{btn("Ver servicio", "custodios.html")}{btn("Cotizar", "contacto.html?servicio=custodios#cotizar", "btn-line", "clipboard")}</div>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="sec white">
  <div class="wrap">
    <div class="sec-head"><span class="tag rv">Por qué VANPROSEG</span><h2 class="display d-lg rv">Seguridad seria, <span class="soft">sin complicaciones</span></h2></div>
    <div class="pillars" style="margin-top:0" data-stagger="120">
      <div class="pillar rv"><i data-icon="shield-check" class="p-ic"></i><h3>Personal evaluado</h3><p>Control de confianza y antecedentes verificados.</p></div>
      <div class="pillar rv"><i data-icon="eye" class="p-ic"></i><h3>Supervisión constante</h3><p>Visitas en campo y un coordinador para ti.</p></div>
      <div class="pillar rv"><i data-icon="file" class="p-ic"></i><h3>Reportes claros</h3><p>Sabes qué pasa en tu operación sin preguntar.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap protocol-wrap">
    <div class="sticky">
      <span class="tag rv">Cómo trabajamos</span>
      <h2 class="display d-lg rv" style="margin:18px 0 26px">De la llamada al servicio en 4 pasos</h2>
      <div class="rv">{btn("Solicitar cotización", icon="clipboard")}</div>
    </div>
    <div class="protocol">
      <div class="rail"><i></i></div>
      <div class="phase"><span class="node">1</span><div><h3>Diagnóstico</h3><p>Revisamos tu lugar o ruta e identificamos riesgos.</p></div></div>
      <div class="phase"><span class="node">2</span><div><h3>Propuesta</h3><p>Plan por escrito con elementos, horarios y costo.</p></div></div>
      <div class="phase"><span class="node">3</span><div><h3>Arranque</h3><p>Asignamos personal y un supervisor acompaña el inicio.</p></div></div>
      <div class="phase"><span class="node">4</span><div><h3>Seguimiento</h3><p>Visitas, reportes y ajustes cuando se necesiten.</p></div></div>
    </div>
  </div>
</section>

<section class="sec alt">
  <div class="wrap map-wrap">
    {MAP}
    <div>
      <span class="tag rv">Cobertura</span>
      <h2 class="display d-md rv" style="margin:18px 0 18px">Base en Estado de México, servicio en todo el país</h2>
      <div class="corridors rv">
        <div class="corridor"><b>Edomex → Querétaro</b><span class="mono">≈ 215 km</span></div>
        <div class="corridor"><b>Edomex → Veracruz</b><span class="mono">≈ 400 km</span></div>
        <div class="corridor"><b>Edomex → Guadalajara</b><span class="mono">≈ 540 km</span></div>
        <div class="corridor"><b>Edomex → Monterrey</b><span class="mono">≈ 910 km</span></div>
      </div>
    </div>
  </div>
</section>

<section class="recruit">
  <div class="wrap recruit-grid">
    <div class="rv"><span class="tag">Bolsa de trabajo</span><h2 class="display d-lg" style="margin:16px 0 14px">¿Quieres trabajar con nosotros?</h2>
      <p>Buscamos guardias, escoltas y custodios. Prestaciones de ley y capacitación pagada.</p></div>
    <div class="rv" style="--d:150ms">{btn("Ver vacantes", "reclutamiento.html", icon="briefcase")}</div>
  </div>
</section>

<section class="sec alt" id="cotizar">
  <div class="wrap quote">
    <div>
      <span class="tag rv">Contacto</span>
      <h2 class="display d-lg rv" style="margin:18px 0 16px">Pide tu cotización</h2>
      <p class="rv">Sin compromiso. Te respondemos en menos de 24 horas.</p>
      <div class="rv">{channels()}</div>
    </div>
    {quote_form()}
  </div>
</section>
""" + TAIL
write("index.html", index)

# ======================= SERVICIOS =======================
servicios = head("Servicios de seguridad privada | VANPROSEG", "Guardias de seguridad, escoltas y custodia de mercancía. Conoce los servicios de VANPROSEG y solicita tu cotización.", "servicios") + \
  phero("Servicios", "Servicios", 'Seguridad <span class="soft">integral</span>', "Tres líneas de servicio que se combinan según lo que necesitas proteger.") + \
  f"""
<section class="sec">
  <div class="wrap">
    <div class="scards" data-stagger="120"><a class="scard rv" href="guardias.html">{ph("guardias", "Guardia en el acceso de un edificio")}<div class="scard-body"><h3>Guardias de seguridad</h3><p>Vigilancia fija, rondines y control de accesos.</p><span class="more">Ver servicio <i data-icon="arrow"></i></span></div></a><a class="scard rv" href="escoltas.html">{ph("escoltas", "Escolta junto a una camioneta")}<div class="scard-body"><h3>Escoltas</h3><p>Protección a pie o en vehículo, con análisis de rutas.</p><span class="more">Ver servicio <i data-icon="arrow"></i></span></div></a><a class="scard rv" href="custodios.html">{ph("custodia", "Custodia de un tractocamión en carretera")}<div class="scard-body"><h3>Custodia de mercancía</h3><p>Acompañamiento en carretera y reporte de entrega.</p><span class="more">Ver servicio <i data-icon="arrow"></i></span></div></a></div>
  </div>
</section>
<section class="sec alt">
  <div class="wrap">
    <div class="sec-head"><span class="tag rv">Incluido siempre</span><h2 class="display d-md rv">Lo que nunca falta</h2></div>
    <div class="pillars" style="margin-top:0" data-stagger="120">
      <div class="pillar rv"><span class="mono">Selección</span><h3>Personal evaluado</h3><p>Control de confianza, antecedentes y referencias.</p></div>
      <div class="pillar rv"><span class="mono">Supervisión</span><h3>Coordinador asignado</h3><p>Un contacto directo y visitas de supervisión.</p></div>
      <div class="pillar rv"><span class="mono">Reporte</span><h3>Bitácoras</h3><p>Informes periódicos de cada servicio.</p></div>
    </div>
  </div>
</section>
""" + cta_band() + TAIL
write("servicios.html", servicios)

# ======================= FICHAS DE SERVICIO =======================
SERV = {
 "guardias": dict(img=("guardias","Guardia en el acceso de un edificio"), code="G-01", title="Guardias de seguridad | VANPROSEG", crumb="Guardias", h1='Guardias <span class="soft">de seguridad</span>',
   desc="Guardias de seguridad para empresas, industrias, comercios y residenciales. Turnos de 12, 24 horas o 24/7 con supervisión. Cotiza con VANPROSEG.",
   wa="Hola, me interesa cotizar un servicio de guardias de seguridad.",
   lead="Vigilancia fija y rondines con personal evaluado, consignas claras y supervisión en campo.",
   spec=[("Turnos","12×12 · 24×24 · 24/7"),("Modalidad","Fijo · rondín · control de accesos"),("Supervisión","Visitas en campo"),("Reporte","Bitácora diaria")],
   incl=[("Control de accesos","Registro de visitantes, proveedores y vehículos."),("Rondines","Recorridos programados con puntos de control."),("Bitácora diaria","Novedades, incidencias y relevos por escrito."),("Supervisión","Verificación de consignas y presentación."),("Uniforme y equipo","Personal identificado, con radio y equipo básico."),("Relevos","Cubrimos faltas para que el puesto nunca quede solo.")],
   para=["Corporativos y oficinas","Industrias, plantas y bodegas","Residenciales y condominios","Comercios y plazas","Escuelas y hospitales","Obras en construcción"],
   faq=[("¿Qué turnos manejan?","Turnos de 12 horas, 24 horas y servicio permanente 24/7, ajustados a tu operación."),("¿Qué pasa si un guardia falta?","Tenemos personal de relevo para cubrir ausencias y mantener el servicio."),("¿Puedo contratar un solo elemento?","Sí. Desde un elemento hasta equipos completos con supervisor.")]),
 "escoltas": dict(img=("escoltas","Escolta junto a una camioneta"), code="E-02", title="Escoltas y protección ejecutiva | VANPROSEG", crumb="Escoltas", h1='Escoltas <span class="soft">profesionales</span>',
   desc="Escoltas para ejecutivos, familias y personalidades. Protección a pie y en vehículo, análisis de rutas y total discreción. Cotiza con VANPROSEG.",
   wa="Hola, me interesa cotizar un servicio de escoltas.",
   lead="Protección personal y ejecutiva con planeación de rutas, discreción y reacción inmediata.",
   spec=[("Modalidad","A pie · vehicular"),("Planeación","Rutas y avanzada"),("Contratación","Evento · día · permanente"),("Enlace","Central 24/7")],
   incl=[("Escolta a pie","Acompañamiento cercano en reuniones y eventos."),("Escolta vehicular","Unidad de apoyo y manejo defensivo."),("Análisis de rutas","Trayectos, horarios y puntos de riesgo."),("Avanzada","Revisión previa de lugares de destino."),("Discreción","Perfil bajo y confidencialidad de agendas."),("Comunicación","Enlace con la central durante el recorrido.")],
   para=["Directivos y empresarios","Familias","Visitantes nacionales y extranjeros","Figuras públicas","Viajes de negocio","Eventos especiales"],
   faq=[("¿Acompañan viajes fuera del Estado de México?","Sí. Coordinamos escoltas para traslados y estancias en distintos estados."),("¿El servicio puede ser por horas o por día?","Sí. Por evento, por día o permanente."),("¿Los escoltas manejan?","Contamos con escoltas con licencia y capacitación en manejo defensivo.")]),
 "custodios": dict(img=("custodia","Custodia de un tractocamión en carretera"), code="C-03", title="Custodia de mercancía en carretera | VANPROSEG", crumb="Custodia", h1='Custodia <span class="soft">de mercancía</span>',
   desc="Custodios para transporte de mercancía en carretera. Acompañamiento, monitoreo del traslado y reporte de entrega en todo México. Cotiza con VANPROSEG.",
   wa="Hola, me interesa cotizar un servicio de custodia de mercancía.",
   lead="Acompañamos tus unidades de carga en carretera para que la mercancía llegue completa y a tiempo.",
   spec=[("Cobertura","Corredores nacionales"),("Monitoreo","Durante todo el trayecto"),("Contratación","Por traslado · recurrente"),("Cierre","Reporte de entrega")],
   incl=[("Custodio en ruta","Personal acompañando la unidad todo el traslado."),("Monitoreo","Seguimiento del recorrido y paradas autorizadas."),("Planeación de ruta","Horarios y trayectos de menor riesgo."),("Protocolos","Procedimientos definidos ante cualquier incidente."),("Reporte de entrega","Evidencia del cierre de cada traslado."),("Cobertura nacional","Principales corredores logísticos del país.")],
   para=["Logística y transporte","Manufactura y distribución","Comercio electrónico y paquetería","Farmacéutica y alimentos","Electrónica y alto valor","Importación y exportación"],
   faq=[("¿Cubren rutas largas?","Sí. Custodias en corredores logísticos de todo el país."),("¿Puedo contratar un solo traslado?","Sí. Traslados puntuales y contratos recurrentes."),("¿Recibo evidencia del servicio?","Al cierre de cada traslado entregamos un reporte del recorrido.")]),
}
for key, s in SERV.items():
    spec = "".join(f'<div><dt>{k}</dt><dd class="v">{v}</dd></div>' for k, v in s["spec"])
    incl = "".join(f'<div class="rv"><i data-icon="check" class="ck"></i><div><h3>{t}</h3></div></div>' for i, (t, d) in enumerate(s["incl"]))
    para = "".join(f"<li>{p}</li>" for p in s["para"])
    html = head(s["title"], s["desc"], "servicios", s["wa"]) + phero(s["crumb"], "Servicio", s["h1"], s["lead"], img=s["img"]) + f"""
<section class="sec">
  <div class="wrap quote" style="align-items:start">
    <div>
      <span class="tag rv">Qué incluye</span>
      <h2 class="display d-md rv" style="margin:18px 0 30px">Un servicio completo</h2>
    </div>
    <dl class="spec rv" style="margin:0">{spec}</dl>
  </div>
  <div class="wrap" style="margin-top:50px"><div class="incl" data-stagger="70">{incl}</div></div>
</section>
<section class="sec white">
  <div class="wrap"><div class="sec-head"><span class="tag rv">Dudas</span><h2 class="display d-md rv">Preguntas frecuentes</h2></div>{faq(s["faq"])}</div>
</section>
""" + cta_band() + TAIL
    write(f"{key}.html", html)

# ======================= NOSOTROS =======================
nosotros = head("Nosotros | VANPROSEG", "Conoce a VANPROSEG: seguridad privada con base en el Estado de México. Vanguardia, protección y seguridad.", "nosotros") + \
  phero("Nosotros", "Quiénes somos", 'Una nueva <span class="soft">generación</span> de seguridad', "VANPROSEG nace para ofrecer seguridad privada seria, cercana y moderna, con personal preparado y procesos claros.", buttons=False, img=("equipo","Equipo de VANPROSEG")) + f"""
<section class="sec alt">
  <div class="wrap">
    <div class="grid-3" data-stagger="120">
      <div class="col rv"><span class="mono">Misión</span><h3>Dar tranquilidad</h3><p>Soluciones integrales de seguridad con personal confiable, capacitado y supervisado.</p></div>
      <div class="col rv"><span class="mono">Visión</span><h3>Ser referencia</h3><p>La empresa de seguridad privada de referencia en México por la calidad de su gente.</p></div>
      <div class="col rv"><span class="mono">Compromiso</span><h3>Cumplir siempre</h3><p>Operar conforme a la normativa vigente, con procesos documentados y transparentes.</p></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="tag rv">Valores</span><h2 class="display d-lg rv">Lo que significa <span class="soft">el nombre</span></h2></div>
    <div class="jobs">
      <div class="job rv"><div><h3>Vanguardia</h3><span class="mono">Tecnología, métodos y capacitación actualizados</span></div></div>
      <div class="job rv"><div><h3>Protección</h3><span class="mono">Cuidamos lo tuyo como si fuera propio</span></div></div>
      <div class="job rv"><div><h3>Seguridad</h3><span class="mono">Procesos claros, supervisión y confidencialidad</span></div></div>
    </div>
  </div>
</section>
""" + cta_band() + TAIL
write("nosotros.html", nosotros)

# ======================= RECLUTAMIENTO =======================
def li(xs): return "".join(f"<li>{x}</li>" for x in xs)
reclut = head("Trabaja con nosotros | VANPROSEG", "Vacantes de guardia, escolta y custodio en VANPROSEG. Requisitos, documentos, prestaciones y postulación.", "reclutamiento", "Hola, me interesa trabajar en VANPROSEG. ¿Me dan información de las vacantes?") + \
  phero("Reclutamiento", "Reclutamiento abierto", 'Únete <span class="soft">al equipo</span>', "Buscamos personas responsables y comprometidas. Estabilidad, prestaciones de ley y capacitación pagada.", buttons=False,
        extra=f'<div class="btn-row rv" style="--d:220ms">{btn("Postularme", "#postular", icon="send")}{wa_btn("Preguntar por WhatsApp")}</div>', img=("equipo","Equipo de VANPROSEG")) + f"""
<section class="sec">
  <div class="wrap">
    <div class="sec-head split"><h2 class="display d-lg rv">Vacantes <span class="soft">abiertas</span></h2><p class="rv">Contratación en Estado de México y otras plazas del país.</p></div>
    <div class="vac-grid">
    <div class="vac-media rv">{ph("vacantes", "Credencial de guardia de seguridad")}</div>
    <div class="jobs">
      <div class="job rv"><div><h3>Guardia de seguridad</h3><span class="mono">Turnos 12×12 y 24×24</span></div><span class="status">Contratando</span></div>
      <div class="job rv"><div><h3>Escolta</h3><span class="mono">Experiencia previa deseable</span></div><span class="status">Contratando</span></div>
      <div class="job rv"><div><h3>Custodio</h3><span class="mono">Disponibilidad para viajar</span></div><span class="status">Contratando</span></div>
      <div class="job rv"><div><h3>Supervisor</h3><span class="mono">Experiencia en coordinación</span></div><span class="status soon">Próximamente</span></div>
    </div>
    </div>
  </div>
</section>
<section class="sec alt">
  <div class="wrap">
    <div class="sec-head"><span class="tag rv">Antes de postularte</span><h2 class="display d-md rv">Requisitos, documentos y beneficios</h2></div>
    <div class="grid-3" data-stagger="120">
      <div class="col rv"><span class="mono">Lista A</span><h3>Requisitos</h3><ul>{li(["Mayor de 18 años","Secundaria terminada (preparatoria deseable)","Sin antecedentes penales","Buena condición física","Disponibilidad de horario","Aprobar evaluaciones de confianza"])}</ul></div>
      <div class="col rv"><span class="mono">Lista B</span><h3>Documentos</h3><ul>{li(["INE vigente","CURP y RFC","Acta de nacimiento","Comprobante de domicilio","Número de Seguro Social","Comprobante de estudios","Carta de no antecedentes penales","2 cartas de recomendación"])}</ul></div>
      <div class="col rv"><span class="mono">Lista C</span><h3>Te ofrecemos</h3><ul>{li(["Sueldo competitivo y pago puntual","Prestaciones de ley desde el primer día","Capacitación pagada","Uniforme y equipo","Crecimiento a supervisor","Ambiente de respeto y disciplina"])}</ul></div>
    </div>
    <p class="mono" style="margin-top:30px;color:var(--fg-muted)">Información provisional, sujeta a cada vacante.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap protocol-wrap">
    <div class="sticky"><span class="tag rv">Proceso</span><h2 class="display d-lg rv" style="margin:20px 0">Así es tu <span class="soft">contratación</span></h2></div>
    <div class="protocol"><div class="rail"><i></i></div>
      <div class="phase"><span class="node">01</span><div><span class="mono">Paso 1</span><h3>Postulación</h3><p>Envía tus datos por el formulario o por WhatsApp.</p></div></div>
      <div class="phase"><span class="node">02</span><div><span class="mono">Paso 2</span><h3>Entrevista</h3><p>Te llamamos para agendar una entrevista.</p></div></div>
      <div class="phase"><span class="node">03</span><div><span class="mono">Paso 3</span><h3>Evaluaciones</h3><p>Exámenes de confianza y revisión de documentos.</p></div></div>
      <div class="phase"><span class="node">04</span><div><span class="mono">Paso 4</span><h3>Alta</h3><p>Curso de inducción, uniforme y asignación de servicio.</p></div></div>
    </div>
  </div>
</section>
<section class="sec alt" id="postular">
  <div class="wrap quote">
    <div><span class="tag rv">Postúlate</span><h2 class="display d-lg rv" style="margin:18px 0 20px">Déjanos <span class="soft">tus datos</span></h2>
      <p class="rv">Recursos Humanos revisa cada solicitud y te contacta.</p>
      <div class="channels rv"><a class="channel" data-wa-link="Hola, me interesa trabajar en VANPROSEG." href="#"><span class="ic"><i data-icon="whatsapp"></i></span><span><span class="mono">WhatsApp de reclutamiento</span><strong>Escríbenos</strong></span><span class="arr"><i data-icon="arrow"></i></span></a>
      <a class="channel" data-mail="rh" href="#"><span class="ic"><i data-icon="mail"></i></span><span><span class="mono">Recursos Humanos</span><strong data-text="correoReclutamiento"></strong></span><span class="arr"><i data-icon="arrow"></i></span></a></div></div>
    <form class="panel rv" data-steps data-title="Postulación de empleo" data-mail="rh" novalidate style="--d:120ms">
      <div class="f-body">
        <div class="panel-top"><span class="tag">Solicitud de empleo</span><span class="mono" data-step-label>Paso 1/2</span></div>
        <h3>Tus datos</h3>
        <div class="steps-bar" style="--n:2" aria-hidden="true"><span></span><span></span></div>
        <div class="fstep">
          <span class="q">¿A qué puesto te postulas?</span>
          <div class="opts">
            <div class="opt"><input type="radio" id="p1" name="puesto" value="Guardia de seguridad" data-label="Puesto" required><label for="p1"><i data-icon="guard"></i>Guardia</label></div>
            <div class="opt"><input type="radio" id="p2" name="puesto" value="Escolta" data-label="Puesto"><label for="p2"><i data-icon="car"></i>Escolta</label></div>
            <div class="opt"><input type="radio" id="p3" name="puesto" value="Custodio" data-label="Puesto"><label for="p3"><i data-icon="truck"></i>Custodio</label></div>
            <div class="opt"><input type="radio" id="p4" name="puesto" value="Supervisor" data-label="Puesto"><label for="p4"><i data-icon="eye"></i>Supervisor</label></div>
          </div>
          <div class="fields two" style="margin-top:14px">
            <div class="field"><label for="r-exp">Experiencia</label><select id="r-exp" data-label="Experiencia"><option value="">Selecciona</option><option>Sin experiencia</option><option>Menos de 1 año</option><option>1 a 3 años</option><option>Más de 3 años</option></select></div>
            <div class="field"><label for="r-edad">Edad</label><input id="r-edad" type="number" min="18" inputmode="numeric" data-label="Edad" required></div>
          </div>
        </div>
        <div class="fstep">
          <div class="fields two">
            <div class="field"><label for="r-nom">Nombre completo</label><input id="r-nom" data-label="Nombre" autocomplete="name" required></div>
            <div class="field"><label for="r-tel">Teléfono</label><input id="r-tel" type="tel" data-label="Teléfono" autocomplete="tel" inputmode="tel" required></div>
            <div class="field"><label for="r-mun">Municipio</label><input id="r-mun" data-label="Municipio" required></div>
            <div class="field"><label for="r-esc">Escolaridad</label><select id="r-esc" data-label="Escolaridad"><option value="">Selecciona</option><option>Secundaria</option><option>Preparatoria</option><option>Licenciatura</option></select></div>
          </div>
          <label class="consent"><input type="checkbox" id="r-ok" required><span>Acepto el <a href="aviso-de-privacidad.html" target="_blank">aviso de privacidad</a>.</span></label>
        </div>
        <p class="f-err" role="alert"></p>
        <div class="f-nav">
          <button type="button" class="btn btn-line back" data-prev>Atrás</button>
          <button type="button" class="btn btn-ink" data-next data-chip="arrow">Continuar</button>
          <a class="btn btn-wa" data-submit="wa" href="#" target="_blank" rel="noopener" data-chip="whatsapp">Enviar por WhatsApp</a>
          <a class="btn btn-line" data-submit="mail" href="#" data-chip="mail">Enviar por correo</a>
        </div>
      </div>
      <div class="f-done"><div class="ok"><i data-icon="check"></i></div><h3>¡Gracias por tu interés!</h3><p class="sub">Recursos Humanos revisará tu solicitud. Ten a la mano tus documentos.</p><button type="button" class="btn btn-line btn-plain" data-again style="margin-top:16px">Enviar otra</button></div>
    </form>
  </div>
</section>
""" + TAIL
write("reclutamiento.html", reclut)

# ======================= CONTACTO =======================
contacto = head("Contacto y cotización | VANPROSEG", "Solicita una cotización de seguridad privada con VANPROSEG por teléfono, WhatsApp o formulario.", "contacto") + \
  phero("Contacto", "Central VANPROSEG", 'Hablemos de <span class="soft">tu seguridad</span>', "Elige el canal que prefieras. Respondemos rápido y sin compromiso.", buttons=False) + f"""
<section class="sec" id="cotizar">
  <div class="wrap quote">
    <div>
      <span class="tag rv">Canales directos</span>
      <h2 class="display d-md rv" style="margin:18px 0 16px">Si es urgente, <span class="soft">llama</span></h2>
      <p class="rv">Para una propuesta formal usa el formulario: llega a la central con todos los datos.</p>
      <div class="rv">{channels()}</div>
      <div class="channels rv" style="margin-top:0;border-top:0">
        <div class="channel"><span class="ic"><i data-icon="pin"></i></span><span><span class="mono">Base de operaciones</span><strong data-text="direccion"></strong></span><span></span></div>
        <div class="channel"><span class="ic"><i data-icon="clock"></i></span><span><span class="mono">Horario</span><strong data-text="horario"></strong></span><span></span></div>
      </div>
    </div>
    {quote_form()}
  </div>
</section>
""" + TAIL
write("contacto.html", contacto)

# ======================= AVISO =======================
aviso = head("Aviso de privacidad | VANPROSEG", "Aviso de privacidad de VANPROSEG.", "") + \
  phero("Aviso de privacidad", "Legal", 'Aviso de <span class="soft">privacidad</span>', "Cómo tratamos y protegemos tus datos personales.", buttons=False) + """
<section class="sec white"><div class="wrap prose">
  <p class="note">Texto modelo provisional. Completar con razón social, domicilio y datos reales, y revisar con un asesor legal antes de publicar.</p>
  <p><strong>[Razón social de VANPROSEG]</strong>, con domicilio en <strong>[domicilio completo]</strong>, es responsable del uso y protección de sus datos personales, conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares.</p>
  <h2>Datos que recabamos</h2><p>Nombre, teléfono, correo electrónico, ubicación y la información que nos comparta al solicitar una cotización o postularse a una vacante.</p>
  <h2>Finalidades</h2><p>Atender solicitudes de cotización, dar seguimiento comercial, prestar los servicios contratados y, en el caso de candidatos, el proceso de reclutamiento.</p>
  <h2>Derechos ARCO</h2><p>Puede acceder, rectificar, cancelar u oponerse al tratamiento de sus datos escribiendo a <a data-mail href="#" data-text="correo"></a>.</p>
  <h2>Cambios</h2><p>Cualquier modificación a este aviso se publicará en esta página.</p>
</div></section>
""" + TAIL
write("aviso-de-privacidad.html", aviso)
print("ok")
