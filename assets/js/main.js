/* =========================================================
   VANPROSEG · Versión 2 · Interacciones
   ========================================================= */
(function () {
  "use strict";
  var C = window.VPS_CONFIG || {};
  var RM = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var page = document.body.getAttribute("data-page") || "";

  var ICONS = {
    shield: '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "shield-check": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    user: '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    users: '<circle cx="9" cy="8" r="4"/><path d="M2 21a7 7 0 0 1 14 0"/><path d="M16 4a4 4 0 0 1 0 8"/><path d="M22 21a7 7 0 0 0-4-6.3"/>',
    guard: '<path d="M12 2 4 5v6c0 5.5 3.4 9.7 8 11 4.6-1.3 8-5.5 8-11V5z"/><circle cx="12" cy="10" r="3"/><path d="M7.5 17.5a5 5 0 0 1 9 0"/>',
    car: '<path d="M5 17h14v-5l-2-5H7l-2 5z"/><path d="M3 12h18"/><circle cx="7.5" cy="17" r="2"/><circle cx="16.5" cy="17" r="2"/>',
    truck: '<path d="M10 17h4V5H2v12h3"/><path d="M14 9h4l4 4v4h-2"/><circle cx="7.5" cy="17.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>',
    route: '<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
    eye: '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    clock: '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    pin: '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    phone: '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    mail: '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
    check: '<path d="M20 6 9 17l-5-5"/>',
    arrow: '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "arrow-left": '<path d="M19 12H5"/><path d="m12 19-7-7 7-7"/>',
    plus: '<path d="M12 5v14M5 12h14"/>',
    briefcase: '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    building: '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
    factory: '<path d="M2 20V8l6 4V8l6 4V4h8v16z"/><path d="M17 16h1M12 16h1M7 16h1"/>',
    home: '<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
    store: '<path d="M3 9 4.5 4h15L21 9"/><path d="M3 9h18v2a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0z"/><path d="M5 13v8h14v-8"/>',
    calendar: '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    school: '<path d="m22 10-10-5-10 5 10 5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
    hardhat: '<path d="M2 18h20"/><path d="M4 18v-3a8 8 0 0 1 16 0v3"/><path d="M10 10V6h4v4"/>',
    file: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
    award: '<circle cx="12" cy="8" r="6"/><path d="M8.2 13.9 7 22l5-3 5 3-1.2-8.1"/>',
    radio: '<circle cx="12" cy="12" r="2"/><path d="M16.2 7.8a6 6 0 0 1 0 8.5M7.8 16.2a6 6 0 0 1 0-8.5M19.1 4.9a10 10 0 0 1 0 14.2M4.9 19.1a10 10 0 0 1 0-14.2"/>',
    clipboard: '<rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="m9 14 2 2 4-4"/>',
    target: '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    lock: '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    star: '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8-6.2-3.2-6.2 3.2L7 14.2 2 9.3l6.9-1z"/>',
    graduation: '<path d="m22 10-10-5-10 5 10 5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/><path d="M22 10v6"/>',
    wallet: '<path d="M20 12V8H6a2 2 0 0 1 0-4h12v4"/><path d="M4 6v12a2 2 0 0 0 2 2h14v-4"/><path d="M18 12a2 2 0 0 0 0 4h4v-4z"/>',
    heart: '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>',
    trending: '<path d="m22 7-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>',
    shirt: '<path d="M20.4 6.6 16 4a4 4 0 0 1-8 0L3.6 6.6a1 1 0 0 0-.5 1.2l1.2 3.6a1 1 0 0 0 1 .6H7v9a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1v-9h1.7a1 1 0 0 0 1-.6l1.2-3.6a1 1 0 0 0-.5-1.2z"/>',
    question: '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>',
    send: '<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/>',
    menu: '<path d="M4 6h16M4 12h16M4 18h16"/>',
    facebook: '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
    instagram: '<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
    linkedin: '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
    tiktok: '<path d="M16 3a5 5 0 0 0 5 5v4a9 9 0 0 1-5-1.5V16a6 6 0 1 1-6-6v4a2 2 0 1 0 2 2V3z"/>'
  };
  var WA_PATH = '<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1.1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.4-.3z"/>';


  function icon(n, cls) {
    if (n === "whatsapp") return '<svg class="icon fill ' + (cls || "") + '" viewBox="0 0 24 24" aria-hidden="true">' + WA_PATH + "</svg>";
    return '<svg class="icon ' + (cls || "") + '" viewBox="0 0 24 24" aria-hidden="true">' + (ICONS[n] || ICONS.shield) + "</svg>";
  }
  function paint(root) { (root || document).querySelectorAll("i[data-icon]").forEach(function (el) { el.outerHTML = icon(el.getAttribute("data-icon"), el.className); }); }
  function wa(msg) { return "https://wa.me/" + C.whatsapp + "?text=" + encodeURIComponent(msg || "Hola, me gustaría información sobre sus servicios de seguridad."); }
  var pageMsg = document.body.getAttribute("data-wa") || "Hola, me gustaría información sobre los servicios de seguridad de VANPROSEG.";
  function chip(n) { return '<span class="chip">' + icon(n || "arrow") + "</span>"; }

  /* ---------- Cortinilla de transición ---------- */
  var wipe = document.createElement("div");
  wipe.className = "wipe"; wipe.setAttribute("aria-hidden", "true");
  wipe.innerHTML = '<img src="assets/img/escudo-white.png" alt="">';
  document.body.appendChild(wipe);

  /* ---------- Encabezado ---------- */
  var NAV = [["index.html", "Inicio", "inicio"], ["servicios.html", "Servicios", "servicios"], ["nosotros.html", "Nosotros", "nosotros"], ["reclutamiento.html", "Reclutamiento", "reclutamiento"], ["contacto.html", "Contacto", "contacto"]];
  var header = document.getElementById("site-header");
  if (header) {
    header.className = "site-header";
    header.innerHTML = '<div class="wrap">' +
      '<a class="brand" href="index.html" aria-label="VANPROSEG, inicio"><img src="assets/img/logo.png" alt="VANPROSEG" width="226" height="42"></a>' +
      '<nav class="nav" aria-label="Principal">' + NAV.map(function (n) { return '<a href="' + n[0] + '"' + (page === n[2] ? ' class="active" aria-current="page"' : "") + ">" + n[1] + "</a>"; }).join("") + "</nav>" +
      '<div class="h-cta"><a class="h-phone" href="tel:' + C.telefonoLink + '">' + icon("phone") + C.telefono + '</a><a class="btn" href="contacto.html#cotizar">Cotizar' + chip() + "</a></div>" +
      '<button class="burger" aria-label="Abrir menú" aria-expanded="false" aria-controls="m-menu"><span></span><span></span></button></div>';
    var mm = document.createElement("div");
    mm.className = "m-menu"; mm.id = "m-menu";
    mm.innerHTML = NAV.map(function (n, i) {
      return '<a class="mm' + (page === n[2] ? " active" : "") + '" href="' + n[0] + '">' + n[1] + icon("arrow") + "</a>";
    }).join("") +
      '<div class="mm-foot"><a class="btn" href="contacto.html#cotizar">Cotizar' + chip("clipboard") + "</a>" +
      '<a class="btn btn-wa" href="' + wa(pageMsg) + '" target="_blank" rel="noopener">WhatsApp' + chip("whatsapp") + "</a></div>";
    header.after(mm);
    var burger = header.querySelector(".burger");
    var setMenu = function (o) { document.body.classList.toggle("menu-open", o); burger.setAttribute("aria-expanded", o); burger.setAttribute("aria-label", o ? "Cerrar menú" : "Abrir menú"); };
    burger.addEventListener("click", function () { setMenu(!document.body.classList.contains("menu-open")); });
    mm.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });
    var lastY = 0;
    window.addEventListener("scroll", function () {
      var y = window.scrollY;
      header.classList.toggle("scrolled", y > 30);
      fab.classList.toggle("away", y < window.innerHeight * 0.7 && page === "inicio");
      if (window.innerWidth >= 900 && document.body.classList.contains("menu-open")) setMenu(false);
      header.classList.toggle("hidden", y > lastY && y > 400 && !document.body.classList.contains("menu-open"));
      lastY = y;
    }, { passive: true });
  }

  /* ---------- Pie ---------- */
  var footer = document.getElementById("site-footer");
  if (footer) {
    footer.className = "site-footer";
    footer.innerHTML = '<div class="wrap"><div class="f-grid">' +
      '<div><img src="assets/img/logo-white.png" alt="VANPROSEG" width="260" height="48" style="width:240px;max-width:100%;height:auto;margin-bottom:20px"><p>Seguridad privada con guardias, escoltas y custodia de mercancía. Base en el Estado de México, operación nacional.</p>' +
      '<div class="socials">' + ["facebook", "instagram", "tiktok", "linkedin"].map(function (r) { return '<a href="' + ((C.redes && C.redes[r]) || "#") + '" aria-label="' + r + '">' + icon(r) + "</a>"; }).join("") + "</div></div>" +
      '<div><h4>Servicios</h4><ul><li><a href="guardias.html">Guardias de seguridad</a></li><li><a href="escoltas.html">Escoltas</a></li><li><a href="custodios.html">Custodia de mercancía</a></li><li><a href="contacto.html#cotizar">Cotizar</a></li></ul></div>' +
      '<div><h4>Empresa</h4><ul><li><a href="nosotros.html">Nosotros</a></li><li><a href="reclutamiento.html">Trabaja con nosotros</a></li><li><a href="contacto.html">Contacto</a></li><li><a href="aviso-de-privacidad.html">Aviso de privacidad</a></li></ul></div>' +
      '<div><h4>Central</h4><ul><li><a class="fc" href="tel:' + C.telefonoLink + '">' + icon("phone") + C.telefono + '</a></li><li><a class="fc" href="' + wa(pageMsg) + '" target="_blank" rel="noopener">' + icon("whatsapp") + 'WhatsApp</a></li><li><a class="fc" href="mailto:' + C.correo + '">' + icon("mail") + C.correo + '</a></li><li class="fc">' + icon("pin") + C.direccion + '</li><li class="fc">' + icon("clock") + C.horario + "</li></ul></div>" +
      '</div>' +
      '<div class="f-bottom"><span>© ' + new Date().getFullYear() + ' VANPROSEG. Todos los derechos reservados.</span><span>Vanguardia · Protección · Seguridad</span></div></div>';
  }

  /* ---------- Acciones fijas ---------- */
  var fab = document.createElement("a");
  fab.className = "wa-fab"; fab.href = wa(pageMsg); fab.target = "_blank"; fab.rel = "noopener";
  fab.innerHTML = '<span class="c">' + icon("whatsapp") + "</span>WhatsApp";
  document.body.appendChild(fab);
  if (page === "inicio" && window.scrollY < window.innerHeight * 0.7) fab.classList.add("away");
  var bar = document.createElement("nav");
  bar.className = "m-bar"; bar.setAttribute("aria-label", "Acciones rápidas");
  bar.innerHTML = '<a class="c" href="tel:' + C.telefonoLink + '">' + icon("phone") + 'Llamar</a><a class="w" href="' + wa(pageMsg) + '" target="_blank" rel="noopener">' + icon("whatsapp") + 'Chat</a><a class="q" href="contacto.html#cotizar">' + icon("clipboard") + "Cotizar</a>";
  document.body.appendChild(bar);

  /* ---------- Datos dentro de la página ---------- */
  document.querySelectorAll("[data-wa-link]").forEach(function (a) { a.href = wa(a.getAttribute("data-wa-link") || pageMsg); a.target = "_blank"; a.rel = "noopener"; });
  document.querySelectorAll("[data-tel]").forEach(function (a) { a.href = "tel:" + C.telefonoLink; });
  document.querySelectorAll("[data-mail]").forEach(function (a) { a.href = "mailto:" + (a.getAttribute("data-mail") === "rh" ? C.correoReclutamiento : C.correo); });
  document.querySelectorAll("[data-text]").forEach(function (el) { var k = el.getAttribute("data-text"); if (C[k]) el.textContent = C[k]; });
  document.querySelectorAll("[data-chip]").forEach(function (b) { b.insertAdjacentHTML("beforeend", chip(b.getAttribute("data-chip"))); });
  paint();

  /* ---------- Reloj de la central ---------- */
  var clocks = document.querySelectorAll("[data-clock]");
  if (clocks.length) {
    var tick = function () {
      var t = new Date().toLocaleTimeString("es-MX", { hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false, timeZone: "America/Mexico_City" });
      var h = parseInt(t.slice(0, 2), 10);
      var turno = h >= 7 && h < 19 ? "Turno diurno" : "Turno nocturno";
      clocks.forEach(function (c) { c.textContent = "CDMX " + t + " · " + turno; });
    };
    tick(); setInterval(tick, 1000);
  }

  /* ---------- Curvas topográficas (fondo del hero) ---------- */
  document.querySelectorAll("canvas.topo").forEach(function (cv) {
    var ctx = cv.getContext("2d"); var w, h, dpr; var t0 = performance.now(); var mx = 0.5, my = 0.5;
    var centers = [[0.78, 0.38, 1], [0.32, 0.86, 0.8], [1.05, 0.95, 0.7]];
    function size() { dpr = Math.min(window.devicePixelRatio || 1, 2); w = cv.clientWidth; h = cv.clientHeight; cv.width = w * dpr; cv.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    function draw(now) {
      var t = (now - t0) / 1000;
      ctx.clearRect(0, 0, w, h);
      var R = Math.max(w, h);
      centers.forEach(function (c, ci) {
        var cx = (c[0] + (mx - 0.5) * 0.03 * (ci + 1)) * w, cy = (c[1] + (my - 0.5) * 0.03 * (ci + 1)) * h;
        for (var k = 1; k < 22; k++) {
          var r0 = k * R * 0.032 * c[2];
          ctx.beginPath();
          for (var a = 0; a <= 64; a++) {
            var ang = a / 64 * Math.PI * 2;
            var n = Math.sin(ang * 3 + k * 0.35 + t * 0.15 + ci) * 0.09 + Math.sin(ang * 5 - k * 0.2 - t * 0.1) * 0.05 + Math.cos(ang * 2 + t * 0.07 + ci * 2) * 0.06;
            var r = r0 * (1 + n);
            var x = cx + Math.cos(ang) * r, y = cy + Math.sin(ang) * r * 0.82;
            a ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
          }
          ctx.closePath();
          var gold = k % 5 === 0;
          ctx.strokeStyle = gold ? "rgba(201,154,46,.28)" : "rgba(10,28,51,.07)";
          ctx.lineWidth = gold ? 1.2 : 1;
          ctx.stroke();
        }
      });
      if (!RM && visible) requestAnimationFrame(draw);
    }
    var visible = true;
    size(); window.addEventListener("resize", function () { size(); if (RM) draw(performance.now()); });
    window.addEventListener("pointermove", function (e) { mx = e.clientX / window.innerWidth; my = e.clientY / window.innerHeight; }, { passive: true });
    if ("IntersectionObserver" in window) new IntersectionObserver(function (en) { var v = en[0].isIntersecting; if (v && !visible && !RM) { visible = true; requestAnimationFrame(draw); } visible = v; }).observe(cv);
    requestAnimationFrame(draw);
  });

  /* ---------- Aparición ---------- */
  var rv = document.querySelectorAll(".rv");
  if ("IntersectionObserver" in window && !RM) {
    var io = new IntersectionObserver(function (en) { en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    rv.forEach(function (el) { io.observe(el); });
  } else rv.forEach(function (el) { el.classList.add("in"); });
  document.querySelectorAll("[data-stagger]").forEach(function (g) { var s = parseInt(g.getAttribute("data-stagger"), 10) || 90; Array.prototype.forEach.call(g.children, function (c, i) { c.style.setProperty("--d", i * s + "ms"); }); });

  /* ---------- Contadores ---------- */
  if ("IntersectionObserver" in window) {
    var cio = new IntersectionObserver(function (en) {
      en.forEach(function (e) {
        if (!e.isIntersecting) return; cio.unobserve(e.target);
        var el = e.target, end = parseFloat(el.getAttribute("data-count")), t0 = null;
        if (RM) { el.textContent = end; return; }
        var step = function (t) { if (!t0) t0 = t; var p = Math.min((t - t0) / 1500, 1); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(step); };
        requestAnimationFrame(step);
      });
    }, { threshold: 0.6 });
    document.querySelectorAll("[data-count]").forEach(function (el) { cio.observe(el); });
  }

  /* ---------- Efectos ligados al scroll ---------- */
  var words = [];
  document.querySelectorAll(".statement").forEach(function (s) {
    var hl = (s.getAttribute("data-hl") || "").split(",");
    s.innerHTML = s.textContent.trim().split(/\s+/).map(function (w) {
      var clean = w.replace(/[.,]/g, "").toLowerCase();
      return '<span class="w' + (hl.indexOf(clean) > -1 ? " hl" : "") + '">' + w + "</span>";
    }).join(" ");
    words.push(s);
  });
  var marquees = document.querySelectorAll(".marquee .track");
  var protocols = document.querySelectorAll(".protocol");
  var para = document.querySelectorAll("[data-parallax]");
  var lastS = window.scrollY, vel = 0;

  function onFrame() {
    var vh = window.innerHeight, s = window.scrollY;
    vel = vel * 0.9 + (s - lastS) * 0.1; lastS = s;
    // Declaración: cada palabra se enciende al avanzar
    words.forEach(function (st) {
      var r = st.getBoundingClientRect(); var p = (vh * 0.85 - r.top) / (r.height + vh * 0.35);
      var ws = st.querySelectorAll(".w"); var n = Math.floor(Math.max(0, Math.min(1, p)) * ws.length);
      ws.forEach(function (w, i) { w.classList.toggle("on", i < n); });
    });
    // Protocolo: la línea se llena
    protocols.forEach(function (pr) {
      var r = pr.getBoundingClientRect(); var p = Math.max(0, Math.min(1, (vh * 0.6 - r.top) / r.height));
      pr.style.setProperty("--fill", (p * 100).toFixed(1) + "%");
      pr.querySelectorAll(".phase").forEach(function (ph) { ph.classList.toggle("on", ph.getBoundingClientRect().top < vh * 0.6); });
    });
    // Parallax
    var mob = window.innerWidth < 768;
    para.forEach(function (el) {
      var host = el.parentElement.getBoundingClientRect(); if (host.bottom < -200 || host.top > vh + 200) return;
      var sp = parseFloat(el.getAttribute("data-parallax")) * (mob ? 0.5 : 1);
      var axis = el.getAttribute("data-axis") === "x";
      var off = (host.top + host.height / 2 - vh / 2) * sp;
      el.style.transform = axis ? "translate3d(" + off.toFixed(1) + "px,0,0)" : "translate3d(0," + off.toFixed(1) + "px,0)";
    });
    // Marquesina: avanza sola y se acelera con el scroll
    marquees.forEach(function (tr) {
      var half = tr.scrollWidth / 2; var dir = tr.parentElement.getAttribute("data-dir") === "r" ? 1 : -1;
      tr._x = (tr._x || 0) + (0.6 + Math.min(Math.abs(vel) * 0.25, 10)) * dir;
      if (Math.abs(tr._x) > half) tr._x = 0;
      tr.style.transform = "translate3d(" + (dir < 0 ? tr._x : tr._x - half) + "px,0,0)";
    });
    requestAnimationFrame(onFrame);
  }
  if (RM) { words.forEach(function (st) { st.querySelectorAll(".w").forEach(function (w) { w.classList.add("on"); }); }); protocols.forEach(function (p) { p.style.setProperty("--fill", "100%"); p.querySelectorAll(".phase").forEach(function (x) { x.classList.add("on"); }); }); }
  else requestAnimationFrame(onFrame);

  /* ---------- FAQ ---------- */
  document.querySelectorAll(".faq details").forEach(function (d) {
    var s = d.querySelector("summary"), a = d.querySelector(".ans"); if (!s || !a || RM) return;
    s.addEventListener("click", function (e) {
      e.preventDefault();
      if (d.open) { a.animate([{ height: a.scrollHeight + "px", opacity: 1 }, { height: "0px", opacity: 0 }], { duration: 300, easing: "ease" }).onfinish = function () { d.open = false; }; }
      else { d.open = true; a.animate([{ height: "0px", opacity: 0 }, { height: a.scrollHeight + "px", opacity: 1 }], { duration: 420, easing: "cubic-bezier(.2,.8,.2,1)" }); }
    });
  });

  /* ---------- Formularios en pasos ---------- */
  document.querySelectorAll("form[data-steps]").forEach(function (form) {
    var steps = form.querySelectorAll(".fstep"), bars = form.querySelectorAll(".steps-bar span"), lab = form.querySelector("[data-step-label]"), err = form.querySelector(".f-err"), cur = 0;
    function show(i) {
      steps.forEach(function (s, k) { s.classList.toggle("active", k === i); });
      bars.forEach(function (b, k) { b.classList.toggle("done", k <= i); });
      if (lab) lab.textContent = "Paso " + (i + 1) + "/" + steps.length;
      form.querySelector("[data-prev]").style.display = i === 0 ? "none" : "";
      form.querySelector("[data-next]").style.display = i === steps.length - 1 ? "none" : "";
      form.querySelectorAll("[data-submit]").forEach(function (b) { b.style.display = i === steps.length - 1 ? "" : "none"; });
      if (err) err.textContent = ""; cur = i;
    }
    function valid(i) {
      var ok = true;
      steps[i].querySelectorAll("[required]").forEach(function (f) {
        var g = f.type === "radio" ? !!form.querySelector('input[name="' + f.name + '"]:checked') : f.type === "checkbox" ? f.checked : f.value.trim() !== "" && f.checkValidity();
        var w = f.closest(".field"); if (w) w.classList.toggle("bad", !g); if (!g) ok = false;
      });
      if (!ok && err) err.textContent = "Faltan datos: completa los campos marcados para continuar.";
      return ok;
    }
    form.querySelector("[data-next]").addEventListener("click", function () { if (valid(cur)) show(cur + 1); });
    form.querySelector("[data-prev]").addEventListener("click", function () { show(Math.max(0, cur - 1)); });
    form.addEventListener("input", function (e) { var w = e.target.closest(".field"); if (w) w.classList.remove("bad"); });
    form.addEventListener("submit", function (e) { e.preventDefault(); });
    function summary() {
      var lines = [(form.getAttribute("data-title") || "Solicitud") + " · web VANPROSEG", ""];
      form.querySelectorAll("[data-label]").forEach(function (f) {
        var v; if (f.type === "radio") { if (!f.checked) return; v = f.value; } else v = f.value.trim();
        if (v) lines.push("• " + f.getAttribute("data-label") + ": " + v);
      });
      return lines.join("\n");
    }
    form.querySelectorAll("[data-submit]").forEach(function (btn) {
      btn.addEventListener("click", function (e) {
        if (!valid(cur)) { e.preventDefault(); return; }
        var text = summary();
        if (btn.getAttribute("data-submit") === "wa") btn.setAttribute("href", wa(text));
        else btn.setAttribute("href", "mailto:" + (form.getAttribute("data-mail") === "rh" ? C.correoReclutamiento : C.correo) + "?subject=" + encodeURIComponent(form.getAttribute("data-title") || "Solicitud web") + "&body=" + encodeURIComponent(text));
        setTimeout(function () { form.querySelector(".f-body").style.display = "none"; form.querySelector(".f-done").classList.add("show"); }, 300);
      });
    });
    var again = form.querySelector("[data-again]");
    if (again) again.addEventListener("click", function () { form.reset(); form.querySelector(".f-body").style.display = ""; form.querySelector(".f-done").classList.remove("show"); show(0); });
    var pre = new URLSearchParams(location.search).get("servicio");
    if (pre) { var r = form.querySelector('input[data-key="' + pre + '"]'); if (r) r.checked = true; }
    show(0);
  });

  /* ---------- Transición entre páginas ---------- */
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a"); if (!a || RM || e.metaKey || e.ctrlKey || e.shiftKey || a.target === "_blank") return;
    var href = a.getAttribute("href") || "";
    if (!href || href.charAt(0) === "#" || /^(https?:|mailto:|tel:)/.test(href)) return;
    var file = href.split("#")[0].split("?")[0];
    if (href.indexOf("#") > -1 && location.pathname.endsWith("/" + file)) return;
    e.preventDefault(); document.body.classList.add("is-leaving");
    setTimeout(function () { window.location.href = href; }, 460);
  });
  window.addEventListener("pageshow", function () { document.body.classList.remove("is-leaving"); document.body.classList.add("is-ready"); });
  setTimeout(function () { document.body.classList.add("is-ready"); }, 60);
})();
