# -*- coding: utf-8 -*-
"""Vector graphics for the site: logo, icons, hero illustration and project covers.
Everything is SVG, so it stays sharp at any screen size."""
import hashlib
import math
import random

MANGO = "#b7e05a"     # lime accent (name kept for older code)
SUN = "#f2c94c"
SAGE = "#a9c79a"
PAPER = "#eef4ea"
LEAF = "#0f2a1b"
INDIGO = "#d4f08a"

COVER_BG = {
    "sms": "#12301f", "map": "#163a22", "agri": "#163a22", "chart": "#0f2a1d", "flow": "#13321f",
    "erp": "#10281c", "web": "#143522", "survey": "#12301f", "ledger": "#0f2a1d", "cloud": "#0e2619",
}


def rng_for(key):
    return random.Random(int(hashlib.md5(key.encode()).hexdigest()[:8], 16))


import logo_paths as LP


def logo(size=38, title=True):
    """FieldBridge Analytics logo mark: orange data rings with green fruit and leaves."""
    t = "<title>FieldBridge Analytics</title>" if title else ""
    return (
        f'<svg viewBox="0 0 {LP.W} {LP.H}" width="{size}" height="{round(size * LP.H / LP.W)}" role="img" aria-label="FieldBridge Analytics logo">{t}'
        f'<path fill="{LP.ORANGE}" fill-rule="evenodd" d="{LP.PO}"/><path fill="{LP.GREEN}" fill-rule="evenodd" d="{LP.PG}"/></svg>'
    )


def favicon_svg(size=64):
    """App and browser icon: the logo on a soft white tile so it shows on light and dark tabs."""
    pad = 70
    vw, vh = LP.W + 2 * pad, LP.H + 2 * pad
    side = max(vw, vh)
    ox, oy = (side - LP.W) / 2, (side - LP.H) / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {side} {side}" width="{size}" height="{size}">'
            f'<rect width="{side}" height="{side}" rx="{side*0.22:.0f}" fill="#f4f7f1"/>'
            f'<g transform="translate({ox:.0f} {oy:.0f})"><path fill="{LP.ORANGE}" fill-rule="evenodd" d="{LP.PO}"/>'
            f'<path fill="{LP.GREEN}" fill-rule="evenodd" d="{LP.PG}"/></g></svg>')


ICON_PATHS = {
    "survey": '<rect x="13" y="6" width="22" height="36" rx="4"/><path d="M18 15h6M18 22h12M18 29h9"/><circle cx="30" cy="15" r="2"/><path d="M21 37h6"/>',
    "chart": '<path d="M7 41h34"/><rect x="10" y="26" width="6" height="15"/><rect x="21" y="18" width="6" height="23"/><rect x="32" y="10" width="6" height="31"/><path d="M8 20 L19 12 L28 15 L40 5"/>',
    "flow": '<rect x="4" y="7" width="11" height="8" rx="2"/><rect x="4" y="20" width="11" height="8" rx="2"/><rect x="4" y="33" width="11" height="8" rx="2"/><rect x="33" y="18" width="11" height="12" rx="2"/><path d="M15 11c9 0 9 13 18 13M15 24h18M15 37c9 0 9-13 18-13"/>',
    "erp": '<rect x="5" y="7" width="38" height="34" rx="3"/><path d="M5 16h38M16 16v25M16 25h27M16 33h27"/>',
    "web": '<rect x="4" y="8" width="40" height="32" rx="3"/><path d="M4 16h40"/><circle cx="9" cy="12" r="1"/><circle cx="13" cy="12" r="1"/><rect x="10" y="22" width="13" height="12"/><path d="M28 23h10M28 28h10M28 33h6"/>',
    "cloud": '<path d="M14 30a8 8 0 1 1 3-15 10 10 0 0 1 19 3 6 6 0 0 1-1 12z"/><path d="M18 36v5M30 36v5M14 41h20"/>',
    "map": '<path d="M4 11l12-5 16 5 12-5v31l-12 5-16-5-12 5z"/><path d="M16 6v31M32 11v31"/><circle cx="24" cy="22" r="3"/>',
    "app": '<rect x="4" y="8" width="30" height="24" rx="3"/><path d="M4 14h30"/><rect x="30" y="18" width="14" height="24" rx="3"/><path d="M35 38h4"/><path d="M10 20h10M10 25h14"/>',
    "train": '<rect x="5" y="7" width="38" height="24" rx="2"/><path d="M15 41l9-10 9 10"/><path d="M12 15h14M12 21h10"/><circle cx="35" cy="17" r="3"/>',
}


def icon(name, size=48, color=None):
    stroke = color or "currentColor"
    return (
        f'<svg class="ic" viewBox="0 0 48 48" width="{size}" height="{size}" fill="none" stroke="{stroke}" '
        f'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON_PATHS[name]}</svg>'
    )


def wa_icon():
    return ('<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7a10.7 10.7 0 0 1-5.5-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.3 14.3 0 0 0 5.5 4.9c2 .9 2.9 1 3.9.8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.2-.3-.3-.6-.4z"/></svg>')


# ---------------------------------------------------------------------------
# Hero illustration: mapped plots and survey points travel into a dashboard
# ---------------------------------------------------------------------------
def hero_art():
    r = rng_for("hero")
    contours = []
    for i in range(9):
        cx, cy = 210, 300
        rad = 40 + i * 32
        pts = []
        for k in range(36):
            a = k / 36 * math.tau
            w = rad * (1 + 0.12 * math.sin(3 * a + i * 0.7) + 0.06 * math.cos(5 * a + i))
            pts.append((cx + w * math.cos(a) * 1.15, cy + w * math.sin(a) * 0.85))
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
        contours.append(f'<path d="{d}" fill="none" stroke="{SAGE}" stroke-width="1" opacity="{0.55 - i*0.04:.2f}"/>')
    plots = [
        [(70, 210), (150, 180), (185, 255), (95, 285)],
        [(165, 170), (250, 150), (275, 225), (195, 248)],
        [(105, 300), (190, 268), (215, 350), (120, 375)],
        [(205, 262), (290, 238), (318, 318), (228, 342)],
        [(60, 395), (130, 382), (150, 455), (72, 470)],
    ]
    fills = [MANGO, SAGE, "#9fc3a8", MANGO, SAGE]
    plot_svg, pts_svg = [], []
    delay = 0.9
    for idx, poly in enumerate(plots):
        d = "M" + " L".join(f"{x} {y}" for x, y in poly) + " Z"
        plot_svg.append(f'<path class="ha-fill" d="{d}" fill="{fills[idx]}" opacity=".22"/>')
        plot_svg.append(f'<path class="ha-plot" d="{d}" fill="none" stroke="{LEAF}" stroke-width="2.2" stroke-linejoin="round"/>')
        for (x, y) in poly:
            pts_svg.append(f'<circle class="ha-pt" style="animation-delay:{delay:.2f}s" cx="{x}" cy="{y}" r="4.2" fill="{LEAF}"/>')
            delay += 0.04
    # dashboard panel
    px, py, pw, ph = 360, 70, 240, 300
    bars = []
    vals = [0.42, 0.55, 0.48, 0.7, 0.64, 0.82, 0.9]
    bw = 20
    for i, v in enumerate(vals):
        h = v * 150
        x = px + 26 + i * (bw + 10)
        y = py + 250 - h
        col = MANGO if i == len(vals) - 1 else "#9fc3a8"
        bars.append(f'<rect class="ha-bar" style="animation-delay:{1.4 + i*0.09:.2f}s" x="{x}" y="{y:.1f}" width="{bw}" height="{h:.1f}" rx="3" fill="{col}"/>')
    line = " ".join(f"{px + 36 + i*(bw+10)},{py + 250 - v*150 - 22:.1f}" for i, v in enumerate(vals))
    return f'''<svg viewBox="0 0 640 590" role="img" aria-labelledby="hero-t hero-d">
<title id="hero-t">From farm plots to a dashboard</title>
<desc id="hero-d">Mapped farm plots with GPS points send data along a path into a dashboard whose bars rise.</desc>
<defs><clipPath id="hero-clip"><rect x="0" y="30" width="640" height="560" rx="28"/></clipPath></defs>
<rect x="0" y="30" width="640" height="560" rx="28" fill="#e4eae1"/>
<g clip-path="url(#hero-clip)">{''.join(contours)}</g>
{''.join(plot_svg)}
{''.join(pts_svg)}
<path class="ha-path" d="M285 300 C 330 300, 320 220, 360 210" fill="none" stroke="{INDIGO}" stroke-width="2.4"/>
<path class="ha-path" d="M150 455 C 300 470, 330 330, 360 320" fill="none" stroke="{INDIGO}" stroke-width="2.4"/>
<g>
<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="16" fill="{LEAF}"/>
<rect x="{px+22}" y="{py+22}" width="80" height="9" rx="4" fill="{SAGE}" opacity=".7"/>
<rect x="{px+22}" y="{py+40}" width="130" height="7" rx="3" fill="{SAGE}" opacity=".35"/>
<path d="M{px+20} {py+250}H{px+pw-20}" stroke="{SAGE}" stroke-opacity=".35"/>
{''.join(bars)}
<polyline class="ha-fill" style="animation-delay:2.1s" points="{line}" fill="none" stroke="{PAPER}" stroke-width="2" stroke-linejoin="round"/>
<rect x="{px+22}" y="{py+268}" width="54" height="12" rx="6" fill="{MANGO}"/>
<rect x="{px+86}" y="{py+268}" width="54" height="12" rx="6" fill="{SAGE}" opacity=".5"/>
</g>
<g transform="translate(400 420)">
<rect width="200" height="120" rx="14" fill="#fff" stroke="{SAGE}"/>
<rect x="18" y="18" width="70" height="8" rx="4" fill="{LEAF}" opacity=".8"/>
<rect x="18" y="38" width="164" height="16" rx="4" fill="#e4eae1"/>
<rect x="18" y="62" width="164" height="16" rx="4" fill="#e4eae1"/>
<rect x="18" y="88" width="16" height="16" rx="3" fill="{LEAF}"/>
<path d="M22 96l3 3 5-6" stroke="#fff" stroke-width="2" fill="none"/>
<rect x="42" y="92" width="90" height="8" rx="4" fill="{SAGE}"/>
</g>
</svg>'''


# ---------------------------------------------------------------------------
# Project covers, 800 x 500
# ---------------------------------------------------------------------------
def _contours(r, n=7, cx=None, cy=None, color=SAGE, op=0.22):
    cx = cx if cx is not None else r.randint(150, 650)
    cy = cy if cy is not None else r.randint(120, 380)
    out = []
    ph = r.random() * 6
    for i in range(n):
        rad = 50 + i * 45
        pts = []
        for k in range(40):
            a = k / 40 * math.tau
            w = rad * (1 + 0.13 * math.sin(3 * a + ph + i * .5) + 0.07 * math.cos(5 * a + i))
            pts.append((cx + w * math.cos(a) * 1.3, cy + w * math.sin(a) * .9))
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z"
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-opacity="{op:.2f}" stroke-width="1.2"/>')
    return "".join(out)


def _map(r):
    s = [aerial_body(r, 800, 500, cell=120, trees=6)]
    for _ in range(r.randint(5, 7)):
        x, y = r.randint(80, 640), r.randint(70, 360)
        w, h = r.randint(70, 140), r.randint(60, 110)
        j = lambda: r.randint(-14, 14)
        poly = [(x + j(), y + j()), (x + w + j(), y + j()), (x + w + j(), y + h + j()), (x + j(), y + h + j())]
        d = "M" + " L".join(f"{a} {b}" for a, b in poly) + " Z"
        col = r.choice([MANGO, SAGE, "#9fc3a8"])
        s.append(f'<path d="{d}" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="2"/>')
        for a, b in poly:
            s.append(f'<circle cx="{a}" cy="{b}" r="3.5" fill="{PAPER}"/>')
    px, py = r.randint(200, 600), r.randint(140, 330)
    s.append(f'<path d="M{px} {py} c-14-20-14-34 0-40 c14 6 14 20 0 40z" fill="{MANGO}"/><circle cx="{px}" cy="{py-26}" r="5" fill="{LEAF}"/>')
    return "".join(s)


def _chart(r):
    s = [_contours(r, 5, op=.12)]
    for i in range(5):
        y = 110 + i * 70
        s.append(f'<path d="M80 {y}H720" stroke="{SAGE}" stroke-opacity=".18"/>')
    n = r.randint(9, 12)
    bw = 560 / n * .6
    vals = [r.uniform(.25, .95) for _ in range(n)]
    for i, v in enumerate(vals):
        x = 90 + i * 560 / n
        h = v * 290
        col = MANGO if v == max(vals) else "#9fc3a8"
        s.append(f'<rect x="{x:.0f}" y="{400-h:.0f}" width="{bw:.0f}" height="{h:.0f}" rx="4" fill="{col}" fill-opacity="{1 if col==MANGO else .55}"/>')
    pts = " ".join(f"{90 + i*560/n + bw/2:.0f},{400 - (v*.6+.25)*290 - 20:.0f}" for i, v in enumerate(sorted(vals)))
    s.append(f'<polyline points="{pts}" fill="none" stroke="{PAPER}" stroke-width="3" stroke-linejoin="round"/>')
    s.append(f'<path d="M80 400H720" stroke="{PAPER}" stroke-opacity=".6" stroke-width="2"/>')
    return "".join(s)


def _flow(r):
    s = [_contours(r, 6, op=.1)]
    n = r.randint(4, 5)
    ys = [80 + i * (340 / (n - 1)) for i in range(n)]
    for y in ys:
        s.append(f'<rect x="70" y="{y-22:.0f}" width="150" height="44" rx="10" fill="{SAGE}" fill-opacity=".2" stroke="{SAGE}" stroke-opacity=".6"/>')
        s.append(f'<rect x="88" y="{y-5:.0f}" width="{r.randint(50,100)}" height="10" rx="5" fill="{SAGE}" fill-opacity=".7"/>')
        s.append(f'<path d="M220 {y:.0f} C 320 {y:.0f}, 320 250, 400 250" fill="none" stroke="{MANGO}" stroke-width="2.5" stroke-dasharray="7 7"/>')
    s.append(f'<rect x="400" y="200" width="110" height="100" rx="18" fill="{MANGO}"/>')
    s.append(f'<path d="M430 235h50M430 250h50M430 265h30" stroke="{LEAF}" stroke-width="5" stroke-linecap="round"/>')
    s.append(f'<path d="M510 250 H 570" stroke="{PAPER}" stroke-width="3"/>')
    s.append(f'<rect x="570" y="150" width="160" height="200" rx="14" fill="{PAPER}" fill-opacity=".95"/>')
    for i in range(4):
        h = r.randint(30, 110)
        s.append(f'<rect x="{592 + i*32}" y="{320-h}" width="20" height="{h}" rx="3" fill="{LEAF}" fill-opacity="{.5 + i*.15:.2f}"/>')
    return "".join(s)


def _erp(r):
    s = [f'<rect x="70" y="60" width="660" height="380" rx="16" fill="{PAPER}" fill-opacity=".96"/>',
         f'<rect x="70" y="60" width="150" height="380" rx="16" fill="{LEAF}"/>',
         f'<rect x="204" y="60" width="16" height="380" fill="{LEAF}"/>']
    for i in range(7):
        s.append(f'<rect x="92" y="{95 + i*42}" width="{r.randint(60,105)}" height="10" rx="5" fill="{SAGE}" fill-opacity="{.9 if i==1 else .45}"/>')
    s.append(f'<rect x="250" y="88" width="180" height="16" rx="8" fill="{LEAF}" fill-opacity=".85"/>')
    s.append(f'<rect x="610" y="82" width="96" height="30" rx="15" fill="{MANGO}"/>')
    for i in range(7):
        y = 140 + i * 40
        s.append(f'<path d="M250 {y+28}H706" stroke="{SAGE}"/>')
        for j, w in enumerate([120, 90, 80, 70]):
            x = 250 + [0, 150, 270, 380][j]
            s.append(f'<rect x="{x}" y="{y+8}" width="{r.randint(40,w)}" height="9" rx="4" fill="{LEAF}" fill-opacity="{.75 if j==0 else .3}"/>')
        if r.random() > .5:
            s.append(f'<rect x="650" y="{y+5}" width="50" height="15" rx="7" fill="{MANGO}" fill-opacity=".6"/>')
    return "".join(s)


def _web(r):
    s = [_contours(r, 5, op=.12),
         f'<rect x="110" y="55" width="580" height="390" rx="14" fill="{PAPER}"/>',
         f'<path d="M110 69a14 14 0 0 1 14-14h552a14 14 0 0 1 14 14v19H110z" fill="{SAGE}"/>']
    for i, c in enumerate(["#e06c5a", MANGO, "#6bb37a"]):
        s.append(f'<circle cx="{132 + i*18}" cy="72" r="5" fill="{c}"/>')
    s.append(f'<rect x="200" y="64" width="300" height="16" rx="8" fill="#fff"/>')
    s.append(f'<rect x="140" y="112" width="230" height="22" rx="6" fill="{LEAF}"/>')
    s.append(f'<rect x="140" y="146" width="200" height="10" rx="5" fill="{LEAF}" fill-opacity=".35"/>')
    s.append(f'<rect x="140" y="164" width="170" height="10" rx="5" fill="{LEAF}" fill-opacity=".35"/>')
    s.append(f'<rect x="140" y="196" width="110" height="30" rx="15" fill="{MANGO}"/>')
    s.append(f'<rect x="410" y="108" width="250" height="140" rx="10" fill="{LEAF}"/>')
    s.append(_contours(r, 3, cx=535, cy=178, color=MANGO, op=.5).replace("stroke-width=\"1.2\"", "stroke-width=\"1.6\""))
    for i in range(3):
        x = 140 + i * 180
        s.append(f'<rect x="{x}" y="276" width="160" height="140" rx="10" fill="#fff" stroke="{SAGE}"/>')
        s.append(f'<rect x="{x+14}" y="290" width="132" height="70" rx="6" fill="{r.choice(["#9fc3a8", MANGO, SAGE])}" fill-opacity=".6"/>')
        s.append(f'<rect x="{x+14}" y="372" width="90" height="9" rx="4" fill="{LEAF}" fill-opacity=".7"/>')
        s.append(f'<rect x="{x+14}" y="390" width="60" height="9" rx="4" fill="{MANGO}"/>')
    # clip overflow of contour helper inside hero block
    return "".join(s)


def _survey(r):
    s = [_map(r).split("<path d=\"M", 1)[0] if False else _contours(r, 7, op=.2)]
    for _ in range(14):
        x, y = r.randint(60, 420), r.randint(60, 440)
        s.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{MANGO}" fill-opacity="{r.uniform(.5,1):.2f}"/>')
    s.append(f'<rect x="490" y="40" width="220" height="420" rx="30" fill="#0e241c" stroke="{SAGE}" stroke-opacity=".5" stroke-width="2"/>')
    s.append(f'<rect x="506" y="70" width="188" height="360" rx="10" fill="{PAPER}"/>')
    s.append(f'<rect x="522" y="88" width="110" height="12" rx="6" fill="{LEAF}"/>')
    for i in range(5):
        y = 120 + i * 58
        s.append(f'<rect x="522" y="{y}" width="{r.randint(80,140)}" height="8" rx="4" fill="{LEAF}" fill-opacity=".45"/>')
        if i % 2 == 0:
            s.append(f'<rect x="522" y="{y+16}" width="156" height="22" rx="5" fill="#fff" stroke="{SAGE}"/>')
        else:
            for k in range(3):
                on = k == r.randint(0, 2)
                s.append(f'<circle cx="{532 + k*48}" cy="{y+27}" r="8" fill="{LEAF if on else "#fff"}" stroke="{LEAF}" stroke-width="1.5"/>')
    s.append(f'<rect x="522" y="404" width="156" height="16" rx="8" fill="{MANGO}"/>')
    return "".join(s)


def _ledger(r):
    s = [f'<rect x="80" y="60" width="640" height="380" rx="12" fill="{PAPER}"/>',
         f'<rect x="80" y="60" width="640" height="40" rx="12" fill="{LEAF}"/>',
         f'<rect x="80" y="88" width="640" height="12" fill="{LEAF}"/>']
    cols = [80, 150, 290, 400, 510, 620, 720]
    for i in range(1, 9):
        y = 100 + i * 36
        s.append(f'<path d="M80 {y}H720" stroke="{SAGE}"/>')
    for x in cols[1:-1]:
        s.append(f'<path d="M{x} 100V440" stroke="{SAGE}"/>')
    for i in range(9):
        y = 100 + i * 36
        for j in range(len(cols) - 1):
            if j == 0:
                s.append(f'<rect x="{cols[j]+16}" y="{y+14}" width="30" height="8" rx="4" fill="{LEAF}" fill-opacity=".4"/>')
            else:
                w = r.randint(30, cols[j+1]-cols[j]-30)
                s.append(f'<rect x="{cols[j+1]-14-w}" y="{y+14}" width="{w}" height="8" rx="4" fill="{LEAF}" fill-opacity=".55"/>')
    hi = r.randint(2, 7)
    s.append(f'<rect x="510" y="{100+hi*36}" width="110" height="36" fill="{MANGO}" fill-opacity=".35" stroke="{MANGO}" stroke-width="2.5"/>')
    s.append(f'<rect x="80" y="404" width="640" height="36" fill="{SAGE}" fill-opacity=".6"/>')
    for i in range(1, 4):
        s.append(f'<rect x="{94+i*0}" y="72" width="{70+i*25}" height="0" />')
    for k, x in enumerate([160, 300, 410]):
        s.append(f'<rect x="{x}" y="73" width="{r.randint(50,90)}" height="12" rx="6" fill="{SAGE}" fill-opacity=".8"/>')
    return "".join(s)


def _cloud(r):
    s = [_contours(r, 6, op=.12)]
    for i in range(3):
        y = 110 + i * 100
        s.append(f'<rect x="120" y="{y}" width="280" height="76" rx="12" fill="{PAPER}" fill-opacity=".95"/>')
        for k in range(3):
            s.append(f'<circle cx="{150 + k*22}" cy="{y+38}" r="6" fill="{["#6bb37a", MANGO, "#6bb37a"][k]}"/>')
        s.append(f'<rect x="230" y="{y+24}" width="140" height="9" rx="4" fill="{LEAF}" fill-opacity=".5"/>')
        s.append(f'<rect x="230" y="{y+44}" width="{r.randint(60,130)}" height="9" rx="4" fill="{LEAF}" fill-opacity=".3"/>')
        s.append(f'<path d="M400 {y+38} C 470 {y+38}, 480 250, 540 250" fill="none" stroke="{MANGO}" stroke-width="2.5"/>')
    s.append(f'<path d="M620 150 l70 28 v60 c0 55-34 90-70 108 c-36-18-70-53-70-108 v-60z" fill="{MANGO}"/>')
    s.append(f'<rect x="598" y="236" width="44" height="38" rx="6" fill="{LEAF}"/><path d="M606 236v-12a14 14 0 0 1 28 0v12" fill="none" stroke="{LEAF}" stroke-width="7"/>')
    return "".join(s)


def _sms(r):
    s = [_contours(r, 7, cx=230, cy=260, op=.18)]
    for _ in range(16):
        x, y = r.randint(50, 380), r.randint(50, 450)
        s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{SAGE}" fill-opacity=".6"/>')
    s.append(f'<rect x="440" y="30" width="250" height="460" rx="34" fill="#0e241c" stroke="{SAGE}" stroke-opacity=".5" stroke-width="2"/>')
    s.append(f'<rect x="456" y="62" width="218" height="410" rx="12" fill="{PAPER}"/>')
    y = 90
    for i in range(4):
        w = r.randint(120, 175)
        if i % 2 == 0:
            s.append(f'<rect x="472" y="{y}" width="{w}" height="62" rx="14" fill="#fff" stroke="{SAGE}"/>')
            s.append(f'<rect x="488" y="{y+16}" width="{w-40}" height="8" rx="4" fill="{LEAF}" fill-opacity=".6"/>')
            s.append(f'<rect x="488" y="{y+34}" width="{w-70}" height="8" rx="4" fill="{LEAF}" fill-opacity=".35"/>')
            s.append(f'<rect x="{472+w-46}" y="{y+40}" width="30" height="12" rx="6" fill="{MANGO}"/>')
        else:
            s.append(f'<rect x="{658-w}" y="{y}" width="{w}" height="48" rx="14" fill="{LEAF}"/>')
            s.append(f'<rect x="{674-w}" y="{y+20}" width="{w-40}" height="8" rx="4" fill="{SAGE}"/>')
        y += 82 if i % 2 == 0 else 66
    s.append(f'<path d="M380 250 C 410 250, 410 200, 440 200" stroke="{MANGO}" stroke-width="2.5" stroke-dasharray="7 7" fill="none"/>')
    return "".join(s)


_DRAW = {"sms": _sms, "map": _map, "agri": _map, "chart": _chart, "flow": _flow, "erp": _erp, "web": _web,
         "survey": _survey, "ledger": _ledger, "cloud": _cloud}


def cover(kind, key, title=""):
    r = rng_for(key)
    bg = COVER_BG.get(kind, LEAF)
    body = _DRAW.get(kind, _map)(r)
    cid = "c" + hashlib.md5(key.encode()).hexdigest()[:6]
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{title}">{t}'
            f'<defs><clipPath id="{cid}"><rect width="800" height="500"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})"><rect width="800" height="500" fill="{bg}"/>{body}</g></svg>')


def fallback_svg(kind, key):
    """Standalone SVG used in photo slots until a real photo is added: an aerial farm scene."""
    r = rng_for(key)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" preserveAspectRatio="xMidYMid slice">'
            f'{aerial_body(r, 1200, 900, cell=170, trees=9)}</svg>')


GREENS = ["#2f5a2c", "#3b6b33", "#4f7d3a", "#6b8f3e", "#26492a", "#86a04a", "#355f30", "#5a8a3c", "#7c9a45", "#a1b45a"]


def aerial_body(r, w=1600, h=900, cell=180, trees=10):
    """Procedural aerial farmland: crop plots with planting rows, hedges, tree clumps, a river and a track."""
    u = f"a{r.randint(0, 999999)}"
    out = [f'<defs>']
    for i, ang in enumerate([20, 70, 115, 160, 35, 95]):
        out.append(f'<pattern id="{u}rw{i}" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate({ang})">'
                   f'<rect width="9" height="3.2" fill="#0b1f10" fill-opacity=".28"/></pattern>')
    out.append(f'<radialGradient id="{u}vg" cx="50%" cy="40%" r="75%"><stop offset="60%" stop-color="#000" stop-opacity="0"/>'
               '<stop offset="100%" stop-color="#04100a" stop-opacity=".55"/></radialGradient>')
    out.append(f'<linearGradient id="{u}hz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9f0c0" stop-opacity=".14"/>'
               '<stop offset=".4" stop-color="#d9f0c0" stop-opacity="0"/></linearGradient>')
    out.append('</defs>')
    out.append(f'<rect width="{w}" height="{h}" fill="#1f3d22"/>')
    pad = cell
    cols = int((w + 2 * pad) / cell) + 1
    rows = int((h + 2 * pad) / (cell * .8)) + 1
    pts = [[(-pad + c * cell + r.uniform(-.28, .28) * cell, -pad + rr * cell * .8 + r.uniform(-.25, .25) * cell)
            for c in range(cols + 1)] for rr in range(rows + 1)]
    rot = r.uniform(-14, 14)
    out.append(f'<g transform="rotate({rot:.1f} {w/2:.0f} {h/2:.0f})">')
    for rr in range(rows):
        for c in range(cols):
            q = [pts[rr][c], pts[rr][c + 1], pts[rr + 1][c + 1], pts[rr + 1][c]]
            d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in q) + " Z"
            out.append(f'<path d="{d}" fill="{r.choice(GREENS)}"/>')
            if r.random() < .72:
                out.append(f'<path d="{d}" fill="url(#{u}rw{r.randint(0, 5)})"/>')
            if r.random() < .12:
                out.append(f'<path d="{d}" fill="#c9b77a" fill-opacity=".35"/>')
            out.append(f'<path d="{d}" fill="none" stroke="#132a15" stroke-opacity=".75" stroke-width="3"/>')
    # hedgerows of trees along some boundaries
    for _ in range(int(trees * 1.6)):
        rr, c = r.randint(0, rows - 1), r.randint(0, cols - 1)
        (x1, y1), (x2, y2) = pts[rr][c], pts[rr][c + 1] if r.random() < .5 else pts[rr + 1][c]
        n = r.randint(6, 12)
        for k in range(n):
            t = k / n
            x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            rad = r.uniform(5, 9)
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad:.1f}" fill="#163418"/><circle cx="{x-2:.0f}" cy="{y-2:.0f}" r="{rad*.55:.1f}" fill="#2e5a2a"/>')
    out.append('</g>')
    # track
    y0 = r.uniform(.25, .75) * h
    out.append(f'<path d="M-20 {y0:.0f} C {w*.3:.0f} {y0 - h*.25:.0f}, {w*.6:.0f} {y0 + h*.3:.0f}, {w+20} {y0 - h*.05:.0f}" fill="none" stroke="#cdb98a" stroke-opacity=".55" stroke-width="6"/>')
    # river
    if r.random() < .7:
        x0 = r.uniform(.15, .85) * w
        d = f"M{x0:.0f} -20 C {x0 + w*.2:.0f} {h*.3:.0f}, {x0 - w*.25:.0f} {h*.6:.0f}, {x0 + w*.05:.0f} {h+20}"
        out.append(f'<path d="{d}" fill="none" stroke="#1b3524" stroke-width="30"/>')
        out.append(f'<path d="{d}" fill="none" stroke="#4f7a76" stroke-width="16"/>')
        out.append(f'<path d="{d}" fill="none" stroke="#7fa7a0" stroke-opacity=".5" stroke-width="5"/>')
    # tree clumps
    for _ in range(trees):
        cx, cy = r.uniform(0, w), r.uniform(0, h)
        for _ in range(r.randint(18, 45)):
            x, y = cx + r.gauss(0, 30), cy + r.gauss(0, 22)
            rad = r.uniform(6, 13)
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad:.1f}" fill="#143016"/><circle cx="{x-2.5:.0f}" cy="{y-2.5:.0f}" r="{rad*.6:.1f}" fill="#2b5527"/>')
    out.append(f'<rect width="{w}" height="{h}" fill="url(#{u}hz)"/><rect width="{w}" height="{h}" fill="url(#{u}vg)"/>')
    return "".join(out)


def aerial_svg(key, w=1600, h=900):
    r = rng_for(key)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">'
            f'{aerial_body(r, w, h, cell=190, trees=14)}</svg>')


def og_svg():
    r = rng_for("og")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">
{aerial_body(r, 1200, 630, cell=150, trees=10)}<rect width="1200" height="630" fill="#08160e" fill-opacity=".72"/>
<g transform="translate(80 70)">{logo(120, False)}</g>
<text x="80" y="330" font-family="Bricolage, sans-serif" font-size="78" font-weight="760" fill="{PAPER}" letter-spacing="-2">From the plot</text>
<text x="80" y="415" font-family="Bricolage, sans-serif" font-size="78" font-weight="760" fill="{MANGO}" letter-spacing="-2">to the dashboard.</text>
<text x="80" y="520" font-family="Public Sans, sans-serif" font-size="30" fill="{SAGE}">FieldBridge Analytics  |  Data systems for West Africa</text>
</svg>'''
