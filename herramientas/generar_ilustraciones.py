import random, os
OUT = "/mnt/project-files/vanproseg-web-v3/assets/img/ph"
os.makedirs(OUT, exist_ok=True)
W, H = 1200, 800
GOLD = "#E4B41C"; SIL = "#040B17"

def wrap(body, sky=("#24466F", "#0A1C33"), glow=None):
    g = ""
    if glow:
        cx, cy, r = glow
        g = f'<circle cx="{cx}" cy="{cy}" r="{r*4}" fill="url(#glow)"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#F3C94A" stop-opacity=".55"/><stop offset=".35" stop-color="#C99A2E" stop-opacity=".18"/><stop offset="1" stop-color="#C99A2E" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#020814" stop-opacity=".55"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1C33" stop-opacity="0"/><stop offset="1" stop-color="#050E1C" stop-opacity=".9"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>{g}
{body}
<rect width="{W}" height="{H}" fill="url(#vig)"/>
</svg>'''

def person(x, b, s=1.0, cap=True, suit=False, fill=SIL):
    def P(v): return v * s
    hy = b - P(268)
    out = [f'<g fill="{fill}">']
    out.append(f'<circle cx="{x}" cy="{hy}" r="{P(25)}"/>')
    out.append(f'<rect x="{x-P(11)}" y="{hy+P(18)}" width="{P(22)}" height="{P(18)}"/>')
    # torso
    out.append(f'<path d="M{x-P(50)},{b-P(222)} Q{x-P(50)},{b-P(236)} {x-P(34)},{b-P(238)} L{x+P(34)},{b-P(238)} Q{x+P(50)},{b-P(236)} {x+P(50)},{b-P(222)} L{x+P(44)},{b-P(118)} L{x-P(44)},{b-P(118)} Z"/>')
    # arms
    out.append(f'<rect x="{x-P(64)}" y="{b-P(228)}" width="{P(20)}" height="{P(118)}" rx="{P(10)}"/>')
    out.append(f'<rect x="{x+P(44)}" y="{b-P(228)}" width="{P(20)}" height="{P(118)}" rx="{P(10)}"/>')
    # legs
    out.append(f'<path d="M{x-P(42)},{b-P(122)} L{x-P(3)},{b-P(122)} L{x-P(6)},{b} L{x-P(38)},{b} Z"/>')
    out.append(f'<path d="M{x+P(3)},{b-P(122)} L{x+P(42)},{b-P(122)} L{x+P(38)},{b} L{x+P(6)},{b} Z"/>')
    if cap:
        out.append(f'<path d="M{x-P(27)},{hy-P(4)} Q{x-P(27)},{hy-P(32)} {x},{hy-P(33)} Q{x+P(27)},{hy-P(32)} {x+P(27)},{hy-P(4)} L{x+P(42)},{hy} L{x-P(27)},{hy+P(1)} Z"/>')
    out.append('</g>')
    if cap:
        out.append(f'<rect x="{x-P(26)}" y="{hy-P(10)}" width="{P(52)}" height="{P(4)}" fill="{GOLD}" opacity=".9"/>')
        out.append(f'<path d="M{x+P(18)},{b-P(212)} l{P(9)},{P(3)} v{P(8)} q0,{P(7)} -{P(9)},{P(11)} q-{P(9)},-{P(4)} -{P(9)},-{P(11)} v-{P(8)} Z" fill="{GOLD}"/>')
        out.append(f'<rect x="{x-P(44)}" y="{b-P(126)}" width="{P(88)}" height="{P(6)}" fill="#1B3556"/>')
    if suit:
        out.append(f'<path d="M{x-P(14)},{b-P(238)} L{x},{b-P(200)} L{x+P(14)},{b-P(238)} Z" fill="#D9E0EA"/>')
        out.append(f'<path d="M{x-P(4)},{b-P(232)} L{x+P(4)},{b-P(232)} L{x+P(6)},{b-P(196)} L{x},{b-P(188)} L{x-P(6)},{b-P(196)} Z" fill="#1B3556"/>')
        out.append(f'<path d="M{x+P(24)},{hy+P(4)} q{P(8)},{P(14)} {P(2)},{P(40)}" stroke="#9FB3CC" stroke-width="{P(2)}" fill="none"/>')
    return "".join(out)

def windows(x0, y0, cols, rows, w, h, gx, gy, seed, lit=.28, base="#1E4269"):
    r = random.Random(seed); o = []
    for i in range(cols):
        for j in range(rows):
            on = r.random() < lit
            o.append(f'<rect x="{x0+i*(w+gx)}" y="{y0+j*(h+gy)}" width="{w}" height="{h}" fill="{GOLD if on else base}" opacity="{(.55+r.random()*.4) if on else .8}"/>')
    return "".join(o)

def skyline(seed, y, col, hmin, hmax, lit=.12):
    r = random.Random(seed); x = -20; o = []
    while x < W:
        w = r.randint(60, 140); h = r.randint(hmin, hmax)
        o.append(f'<rect x="{x}" y="{y-h}" width="{w}" height="{h+400}" fill="{col}"/>')
        for i in range(w // 22):
            for j in range(h // 30):
                if r.random() < lit:
                    o.append(f'<rect x="{x+8+i*22}" y="{y-h+12+j*30}" width="8" height="12" fill="{GOLD}" opacity=".5"/>')
        x += w + r.randint(4, 18)
    return "".join(o)

# ---------- Guardias: acceso de edificio ----------
g = skyline(3, 260, "#183659", 40, 160, .08)
g += '<rect x="130" y="110" width="940" height="560" fill="#0F2747"/>'
g += '<rect x="130" y="110" width="940" height="14" fill="#1B3B63"/>'
g += windows(170, 150, 13, 5, 50, 42, 18, 22, 7)
g += '<rect x="440" y="455" width="330" height="16" fill="#C99A2E"/>'
g += '<rect x="470" y="471" width="270" height="199" fill="#2B5A8A" opacity=".55"/>'
g += '<rect x="603" y="471" width="4" height="199" fill="#0A1C33"/><rect x="470" y="471" width="270" height="4" fill="#0A1C33"/>'
g += '<rect x="480" y="490" width="110" height="170" fill="#F3C94A" opacity=".12"/>'
g += f'<rect x="0" y="668" width="{W}" height="140" fill="#071427"/><rect x="0" y="668" width="{W}" height="6" fill="#1B3556"/>'
g += '<rect x="960" y="560" width="22" height="110" rx="4" fill="#0B1A30"/><rect x="975" y="568" width="210" height="12" rx="6" fill="#D9E0EA"/>'
g += "".join(f'<rect x="{995+i*44}" y="568" width="22" height="12" fill="#C0392B" opacity=".85"/>' for i in range(4))
g += '<ellipse cx="820" cy="702" rx="80" ry="10" fill="#000" opacity=".35"/>'
g += person(820, 700, .95)
open(f"{OUT}/guardias.svg", "w").write(wrap(g))

# ---------- Escoltas: camioneta y escolta ----------
e = skyline(11, 520, "#12294A", 120, 360, .1)
e += skyline(5, 560, "#0C1F3A", 60, 200, .06)
e += f'<rect x="0" y="600" width="{W}" height="210" fill="#060F1E"/>'
e += "".join(f'<rect x="{x}" y="716" width="70" height="6" fill="{GOLD}" opacity=".55"/>' for x in range(20, W, 150))
e += '<ellipse cx="610" cy="690" rx="330" ry="16" fill="#000" opacity=".45"/>'
e += '<path d="M280,682 L280,610 Q285,582 322,576 L430,570 L512,492 Q524,482 546,482 L812,482 Q840,482 856,506 L898,570 Q932,578 938,606 L940,682 Z" fill="#050C18"/>'
e += '<path d="M450,568 L520,500 Q528,494 540,494 L640,494 L640,568 Z" fill="#244B78" opacity=".75"/>'
e += '<path d="M652,494 L800,494 Q822,494 834,512 L870,568 L652,568 Z" fill="#244B78" opacity=".75"/>'
e += '<path d="M300,600 L930,600" stroke="#1E3A5F" stroke-width="3"/>'
e += '<rect x="918" y="590" width="22" height="12" rx="3" fill="#F3C94A"/><rect x="280" y="596" width="14" height="12" rx="3" fill="#C0392B"/>'
for cx in (400, 820):
    e += f'<circle cx="{cx}" cy="682" r="52" fill="#02070F"/><circle cx="{cx}" cy="682" r="26" fill="#1B3556"/><circle cx="{cx}" cy="682" r="8" fill="#0A1C33"/>'
e += '<ellipse cx="1040" cy="702" rx="70" ry="9" fill="#000" opacity=".4"/>'
e += person(1040, 700, .95, cap=False, suit=True)
open(f"{OUT}/escoltas.svg", "w").write(wrap(e, sky=("#2A4E7A", "#0A1C33"), glow=(860, 520, 60)))

# ---------- Custodia: tractocamión en carretera ----------
c = '<circle cx="900" cy="430" r="64" fill="#F3C94A" opacity=".9"/>'
c += '<polygon points="0,560 160,380 300,470 460,330 640,500 780,400 980,540 1120,420 1200,470 1200,600 0,600" fill="#16345A"/>'
c += '<polygon points="0,600 220,470 380,540 560,450 760,560 960,480 1200,580 1200,620 0,620" fill="#0E2442"/>'
c += f'<rect x="0" y="610" width="{W}" height="110" fill="#081428"/>'
c += "".join(f'<rect x="{x}" y="662" width="80" height="6" fill="{GOLD}" opacity=".6"/>' for x in range(0, W, 160))
c += f'<rect x="0" y="720" width="{W}" height="90" fill="#040B17"/>'
c += '<ellipse cx="470" cy="652" rx="400" ry="14" fill="#000" opacity=".45"/>'
c += '<rect x="90" y="420" width="560" height="200" rx="6" fill="#0D2440"/>'
c += '<rect x="90" y="420" width="560" height="200" rx="6" fill="none" stroke="#1E3A5F" stroke-width="3"/>'
c += '<rect x="90" y="596" width="560" height="10" fill="#C99A2E"/>'
c += "".join(f'<rect x="{x}" y="436" width="4" height="150" fill="#14304F"/>' for x in range(150, 640, 60))
c += '<rect x="650" y="580" width="40" height="30" fill="#050C18"/>'
c += '<path d="M690,620 L690,500 Q690,470 720,466 L800,462 Q826,462 836,490 L860,560 Q868,572 868,590 L868,620 Z" fill="#050C18"/>'
c += '<path d="M730,480 L795,478 Q810,478 816,494 L832,540 L730,540 Z" fill="#244B78" opacity=".8"/>'
c += '<rect x="854" y="572" width="16" height="12" rx="3" fill="#F3C94A"/>'
for cx in (170, 240, 560, 630, 760, 820):
    c += f'<circle cx="{cx}" cy="634" r="30" fill="#02070F"/><circle cx="{cx}" cy="634" r="13" fill="#1B3556"/>'
c += '<ellipse cx="1050" cy="652" rx="130" ry="10" fill="#000" opacity=".4"/>'
c += '<path d="M930,644 L930,590 Q934,572 956,570 L990,568 L1022,530 Q1030,522 1044,522 L1110,522 Q1126,522 1132,540 L1144,570 Q1166,574 1168,592 L1168,644 Z" fill="#050C18"/>'
c += '<path d="M1030,566 L1050,536 L1104,536 L1104,566 Z" fill="#244B78" opacity=".8"/>'
c += '<rect x="1060" y="512" width="44" height="10" rx="3" fill="#F3A81C"/>'
for cx in (978, 1120):
    c += f'<circle cx="{cx}" cy="644" r="26" fill="#02070F"/><circle cx="{cx}" cy="644" r="11" fill="#1B3556"/>'
open(f"{OUT}/custodia.svg", "w").write(wrap(c, sky=("#2C5079", "#0D2340"), glow=(900, 430, 64)))

# ---------- Equipo ----------
q = '<path d="M600,90 L820,170 L820,380 Q820,560 600,690 Q380,560 380,380 L380,170 Z" fill="#C99A2E" opacity=".09"/>'
q += '<path d="M600,140 L775,204 L775,384 Q775,528 600,632 Q425,528 425,384 L425,204 Z" fill="none" stroke="#E4B41C" stroke-opacity=".18" stroke-width="3"/>'
q += f'<rect x="0" y="690" width="{W}" height="120" fill="#06101F"/>'
for x, s, sh in ((250, .92, .3), (950, .92, .3), (420, 1.02, .4), (780, 1.02, .4), (600, 1.1, .5)):
    q += f'<ellipse cx="{x}" cy="{712}" rx="{80*s}" ry="10" fill="#000" opacity="{sh}"/>'
    q += person(x, 710, s, cap=True)
open(f"{OUT}/equipo.svg", "w").write(wrap(q, sky=("#264A74", "#0A1C33")))
print("ok", os.listdir(OUT))

# ---------- Vacantes: credencial y guardia ----------
v = '<circle cx="840" cy="300" r="260" fill="#C99A2E" opacity=".07"/>'
v += f'<rect x="0" y="690" width="{W}" height="120" fill="#06101F"/>'
v += '<ellipse cx="380" cy="712" rx="90" ry="11" fill="#000" opacity=".4"/>'
v += person(380, 710, 1.12)
v += '<g transform="rotate(-6 820 420)">'
v += '<rect x="640" y="210" width="360" height="460" rx="28" fill="#000" opacity=".25" transform="translate(10 14)"/>'
v += '<rect x="640" y="210" width="360" height="460" rx="28" fill="#F4F6F9"/>'
v += '<rect x="640" y="210" width="360" height="92" rx="28" fill="#0A1C33"/><rect x="640" y="270" width="360" height="32" fill="#0A1C33"/>'
v += '<rect x="782" y="180" width="76" height="46" rx="12" fill="#C99A2E"/><rect x="800" y="196" width="40" height="10" rx="5" fill="#0A1C33"/>'
v += '<path d="M700,246 l18,-7 l18,7 v14 q0,14 -18,22 q-18,-8 -18,-22 Z" fill="#E4B41C"/>'
v += '<rect x="752" y="244" width="150" height="12" rx="6" fill="#F4F6F9" opacity=".9"/><rect x="752" y="264" width="96" height="9" rx="4.5" fill="#F4F6F9" opacity=".5"/>'
v += '<rect x="740" y="330" width="160" height="170" rx="18" fill="#D5DDE8"/>'
v += '<circle cx="820" cy="400" r="34" fill="#8C9BB0"/><path d="M766,500 q0,-62 54,-62 q54,0 54,62 Z" fill="#8C9BB0"/>'
v += '<rect x="700" y="528" width="240" height="16" rx="8" fill="#0A1C33"/>'
v += '<rect x="730" y="558" width="180" height="11" rx="5.5" fill="#8C9BB0"/>'
v += '<rect x="700" y="600" width="240" height="40" rx="20" fill="#E4B41C"/><rect x="760" y="615" width="120" height="10" rx="5" fill="#0A1C33"/>'
v += '</g>'
open(f"{OUT}/vacantes.svg", "w").write(wrap(v, sky=("#264A74", "#0A1C33")))
