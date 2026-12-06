# -*- coding: utf-8 -*-
"""
Screen mockups for the FieldBridge Analytics website.

Every image is built in code from HTML (laptops, phones, dashboards, forms), then saved
as a JPG. Nothing is AI generated. The images go into:
    static/img/photos/     fixed photo spots (services, industries, home, about)
    static/img/projects/   one cover per project

Run (only needed when you want to regenerate them):
    pip install playwright pillow
    python -m playwright install chromium
    python tools/mockups.py

A real photo you add later with the same file name simply replaces the mockup.
"""
import asyncio
import hashlib
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
sys.path.insert(0, SRC)
import content as C  # noqa: E402

FONTS = os.path.join(SRC, "static", "fonts")
PHOTOS = os.path.join(SRC, "static", "img", "photos")
PROJECTS = os.path.join(SRC, "static", "img", "projects")
KEEP = {"george-kumah.jpg"}  # real photos that must never be overwritten

GREEN, DARK, ORANGE, LIME = "#1f6b3a", "#12301f", "#f39a35", "#b7e05a"


def rng(key):
    return random.Random(int(hashlib.md5(key.encode()).hexdigest()[:8], 16))


# ---------------------------------------------------------------------------
# Base CSS: scene, devices and a small light UI kit like the OrchardOne screens
# ---------------------------------------------------------------------------
def _font64(name):
    import base64
    with open(os.path.join(FONTS, name), "rb") as f:
        return base64.b64encode(f.read()).decode()


CSS = f"""
@font-face {{ font-family: B; src: url(data:font/woff2;base64,{_font64("bricolage.woff2")}) format("woff2"); font-weight: 200 800; font-stretch: 75% 100%; }}
@font-face {{ font-family: P; src: url(data:font/woff2;base64,{_font64("publicsans.woff2")}) format("woff2"); font-weight: 100 900; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 100%; height: 100%; }}
body {{ font-family: P, sans-serif; color: #1b2a20; overflow: hidden; }}
.scene {{ position: relative; width: 100%; height: 100%; overflow: hidden;
  background: radial-gradient(60% 70% at 85% 15%, rgba(183,224,90,.28), transparent 60%),
              radial-gradient(50% 60% at 10% 100%, rgba(47,107,63,.55), transparent 70%),
              linear-gradient(160deg, #15402a, #0b1f14 70%); }}
.scene::before {{ content: ""; position: absolute; inset: 0; opacity: .08;
  background-image: repeating-radial-gradient(circle at 20% 30%, #d9f0c0 0 1px, transparent 1px 46px); }}
.tag {{ position: absolute; z-index: 5; background: {ORANGE}; color: #1a1205; font: 700 13px P; padding: 7px 13px; border-radius: 999px; box-shadow: 0 8px 20px rgba(0,0,0,.25); }}
.tag.lime {{ background: {LIME}; }}
.tag.white {{ background: #fff; color: #12301f; }}
.headline {{ position: absolute; z-index: 5; color: #fff; font: 760 34px/1.05 B; font-stretch: 88%; letter-spacing: -.02em; }}
.headline small {{ display: block; font: 600 15px/1.3 P; color: {ORANGE}; margin-top: 8px; letter-spacing: 0; }}

/* Laptop */
.laptop {{ position: absolute; z-index: 2; }}
.laptop .lid {{ background: #1b211e; border-radius: 14px 14px 4px 4px; padding: 10px 10px 14px; box-shadow: 0 30px 60px rgba(0,0,0,.45); }}
.laptop .screen {{ background: #f4f6f2; border-radius: 4px; overflow: hidden; position: relative; }}
.laptop .base {{ height: 14px; margin: 0 -7%; background: linear-gradient(#c9cfcb, #8e9893); border-radius: 0 0 14px 14px; }}
.laptop .base::after {{ content: ""; display: block; width: 18%; height: 5px; margin: 0 auto; background: #77817c; border-radius: 0 0 6px 6px; }}

/* Phone */
.phone {{ position: absolute; z-index: 3; background: #0d1511; border-radius: 34px; padding: 9px; box-shadow: 0 30px 60px rgba(0,0,0,.5); }}
.phone .screen {{ background: #f4f6f2; border-radius: 26px; overflow: hidden; height: 100%; position: relative; }}
.phone .notch {{ position: absolute; top: 9px; left: 50%; transform: translateX(-50%); width: 34%; height: 18px; background: #0d1511; border-radius: 0 0 12px 12px; z-index: 4; }}
.sbar {{ height: 26px; display: flex; justify-content: space-between; align-items: center; padding: 0 16px; font: 600 10px P; color: #1b2a20; }}

/* App UI */
.app {{ display: flex; height: 100%; font-size: 10px; }}
.side {{ width: 19%; background: {DARK}; color: #cfe0cf; padding: 12px 8px; flex: none; }}
.side .logo {{ display: flex; gap: 6px; align-items: center; color: #fff; font: 700 11px B; margin-bottom: 14px; }}
.side .logo i {{ width: 18px; height: 18px; border-radius: 5px; background: {ORANGE}; display: inline-block; }}
.side a {{ display: block; padding: 5px 7px; border-radius: 5px; margin-bottom: 2px; font-size: 9px; }}
.side a.on {{ background: #2a6b43; color: #fff; }}
.main {{ flex: 1; padding: 12px 14px; overflow: hidden; }}
.top {{ display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 10px; }}
.top h1 {{ font: 700 15px B; color: #12301f; }}
.top p {{ font-size: 8.5px; color: #6c7a70; margin-top: 2px; }}
.btn {{ background: {GREEN}; color: #fff; font: 600 8.5px P; padding: 5px 9px; border-radius: 5px; white-space: nowrap; }}
.btn.o {{ background: {ORANGE}; color: #1a1205; }}
.kpis {{ display: grid; gap: 7px; margin-bottom: 9px; }}
.kpi {{ background: #fff; border: 1px solid #e2e8df; border-radius: 7px; padding: 7px 8px; }}
.kpi small {{ display: block; font-size: 7.5px; color: #6c7a70; }}
.kpi b {{ display: block; font: 700 15px B; color: #12301f; margin: 2px 0 3px; }}
.kpi .bar {{ height: 3px; border-radius: 3px; background: #e6ece3; overflow: hidden; }}
.kpi .bar i {{ display: block; height: 100%; background: {GREEN}; }}
.kpi em {{ font-style: normal; font-size: 7px; color: #6c7a70; }}
.card {{ background: #fff; border: 1px solid #e2e8df; border-radius: 7px; padding: 8px 9px; overflow: hidden; }}
.card h4 {{ font: 700 9.5px P; color: #12301f; margin-bottom: 6px; display: flex; justify-content: space-between; }}
.card h4 span {{ font-weight: 500; color: #6c7a70; font-size: 8px; }}
.grid2 {{ display: grid; grid-template-columns: 1.4fr 1fr; gap: 8px; }}
.prog {{ display: grid; grid-template-columns: 34% 1fr 22px; gap: 6px; align-items: center; margin-bottom: 5px; font-size: 8px; }}
.prog .t {{ height: 6px; background: #e6ece3; border-radius: 4px; overflow: hidden; display: flex; }}
.prog .t i {{ background: {GREEN}; }} .prog .t u {{ background: {ORANGE}; }}
table {{ width: 100%; border-collapse: collapse; font-size: 8px; }}
th {{ text-align: left; color: #6c7a70; font-weight: 600; padding: 4px 4px; border-bottom: 1px solid #e2e8df; }}
td {{ padding: 4px 4px; border-bottom: 1px solid #eef2ec; white-space: nowrap; }}
.pill {{ display: inline-block; font-size: 7px; font-weight: 700; padding: 2px 6px; border-radius: 99px; background: #e3f1e6; color: {GREEN}; }}
.pill.o {{ background: #fdeedb; color: #a35f10; }}
.pill.r {{ background: #fde4e1; color: #b0392c; }}

/* Phone app */
.ph {{ font-size: 10px; height: 100%; display: flex; flex-direction: column; }}
.ph .hd {{ background: {DARK}; color: #fff; padding: 8px 14px 14px; }}
.ph .hd small {{ color: #b8cdb9; font-size: 9px; }}
.ph .hd h3 {{ font: 700 15px B; margin: 2px 0 8px; display: flex; justify-content: space-between; align-items: center; }}
.ph .hd .chips {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; }}
.ph .hd .chips div {{ background: rgba(255,255,255,.1); border-radius: 7px; padding: 6px; }}
.ph .hd .chips b {{ display: block; font: 700 14px B; }}
.ph .hd .chips span {{ font-size: 7.5px; color: #cfe0cf; }}
.ph .bd {{ padding: 10px 11px; flex: 1; overflow: hidden; }}
.ph .tile2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 7px; margin-bottom: 8px; }}
.ph .row {{ display: flex; gap: 8px; align-items: center; background: #fff; border: 1px solid #e2e8df; border-radius: 8px; padding: 7px 8px; margin-bottom: 6px; }}
.ph .row i {{ width: 24px; height: 24px; border-radius: 7px; background: #fdeedb; flex: none; display: grid; place-items: center; color: #a35f10; font-style: normal; font-weight: 800; font-size: 11px; }}
.ph .row div {{ flex: 1; min-width: 0; }}
.ph .row b {{ display: block; font-size: 9.5px; }}
.ph .row span {{ font-size: 7.5px; color: #6c7a70; }}
.ph .nav {{ display: flex; justify-content: space-around; border-top: 1px solid #e2e8df; background: #fff; padding: 7px 0 10px; font-size: 7.5px; color: #6c7a70; }}
.ph .nav b {{ color: {GREEN}; }}
.fld {{ margin-bottom: 7px; }}
.fld label {{ display: block; font-size: 8px; color: #6c7a70; margin-bottom: 3px; }}
.fld div {{ background: #fff; border: 1px solid #d9e1d6; border-radius: 6px; padding: 6px 8px; font-size: 9.5px; }}
.warn {{ background: #fdf3df; color: #8a5a10; font-size: 8px; padding: 6px 9px; border-radius: 6px; margin-bottom: 8px; }}
.seg {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; }}
.seg span {{ border: 1px solid #d9e1d6; background: #fff; text-align: center; padding: 5px; border-radius: 6px; font-size: 8.5px; }}
.seg span.on {{ border-color: {GREEN}; background: #e3f1e6; color: {GREEN}; font-weight: 700; }}
.ph .save {{ background: {GREEN}; color: #fff; text-align: center; padding: 9px; border-radius: 8px; font-weight: 700; margin: 4px 11px 12px; }}
.bub {{ max-width: 82%; padding: 7px 9px; border-radius: 12px; margin-bottom: 7px; font-size: 9px; line-height: 1.35; }}
.bub.in {{ background: #fff; border: 1px solid #e2e8df; border-bottom-left-radius: 3px; }}
.bub.out {{ background: #dff3d9; margin-left: auto; border-bottom-right-radius: 3px; }}
.bub small {{ display: block; color: #7d8a80; font-size: 7px; margin-top: 3px; }}

/* Website */
.site {{ height: 100%; background: #fff; font-size: 10px; }}
.site .nv {{ display: flex; justify-content: space-between; align-items: center; padding: 9px 16px; border-bottom: 1px solid #eee; }}
.site .nv b {{ font: 760 13px B; }}
.site .nv span {{ font-size: 8.5px; color: #555; margin-left: 10px; }}
.site .hero {{ padding: 22px 16px; display: grid; grid-template-columns: 1.1fr 1fr; gap: 14px; align-items: center; }}
.site .hero h2 {{ font: 780 22px/1.05 B; letter-spacing: -.02em; margin-bottom: 7px; }}
.site .hero p {{ font-size: 9px; color: #555; margin-bottom: 9px; }}
.site .img {{ border-radius: 10px; height: 120px; }}
.site .cards {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 9px; padding: 0 16px; }}
.site .cards div {{ border: 1px solid #eee; border-radius: 8px; overflow: hidden; }}
.site .cards i {{ display: block; height: 54px; }}
.site .cards b {{ display: block; font-size: 9px; padding: 6px 7px 2px; }}
.site .cards span {{ display: block; font-size: 8px; padding: 0 7px 7px; color: #a35f10; font-weight: 700; }}

/* Terminal and code */
.term {{ background: #0f1512; color: #cfe0cf; height: 100%; font: 9.5px/1.55 ui-monospace, Menlo, Consolas, monospace; padding: 12px 14px; }}
.term .g {{ color: {LIME}; }} .term .o {{ color: {ORANGE}; }} .term .d {{ color: #6f8577; }}

/* Slide */
.slide {{ height: 100%; background: #fff; padding: 22px 26px; display: grid; grid-template-columns: 1.1fr 1fr; gap: 18px; }}
.slide h2 {{ font: 780 22px/1.1 B; color: #12301f; margin-bottom: 10px; }}
.slide li {{ list-style: none; font-size: 10px; margin-bottom: 7px; padding-left: 16px; position: relative; }}
.slide li::before {{ content: ""; position: absolute; left: 0; top: 3px; width: 8px; height: 8px; border-radius: 2px; background: {ORANGE}; }}

/* Spreadsheet */
.xl {{ height: 100%; background: #fff; font-size: 8.5px; display: flex; flex-direction: column; }}
.xl .rib {{ background: #1d6b3f; color: #fff; padding: 6px 10px; font: 700 10px P; display: flex; gap: 12px; }}
.xl .rib span {{ font-weight: 500; opacity: .85; }}
.xl .fx {{ border-bottom: 1px solid #ddd; padding: 4px 8px; color: #555; font-family: ui-monospace, monospace; }}
.xl table td, .xl table th {{ border: 1px solid #e3e3e3; padding: 3px 5px; }}
.xl table th {{ background: #f2f5f1; color: #333; text-align: center; }}
.xl .hi {{ background: #fff3dc; outline: 2px solid {ORANGE}; }}
.xl .tabs {{ margin-top: auto; display: flex; gap: 2px; background: #f2f2f2; padding: 4px 6px; }}
.xl .tabs span {{ padding: 3px 9px; background: #e5e5e5; border-radius: 3px 3px 0 0; }}
.xl .tabs span.on {{ background: #fff; color: #1d6b3f; font-weight: 700; }}

/* Receipt */
.rcpt {{ background: #fff; height: 100%; padding: 18px 20px; font-size: 9px; }}
.rcpt h2 {{ font: 780 18px B; color: #12301f; }}
"""


# ---------------------------------------------------------------------------
# Small building blocks
# ---------------------------------------------------------------------------
def kpis(items, cols=None):
    cols = cols or len(items)
    out = []
    for label, value, sub, pct in items:
        out.append(f'<div class="kpi"><small>{label}</small><b>{value}</b><div class="bar"><i style="width:{pct}%"></i></div><em>{sub}</em></div>')
    return f'<div class="kpis" style="grid-template-columns:repeat({cols},1fr)">{"".join(out)}</div>'


def bars_svg(vals, w=300, h=110, hi=None, color=GREEN, labels=None):
    n = len(vals)
    mx = max(vals) * 1.1
    bw = w / n * .62
    s = [f'<svg viewBox="0 0 {w} {h + 14}" width="100%" style="display:block">']
    for k in range(1, 4):
        y = h - h * k / 4
        s.append(f'<line x1="0" x2="{w}" y1="{y:.0f}" y2="{y:.0f}" stroke="#eef2ec"/>')
    for i, v in enumerate(vals):
        x = i * w / n + (w / n - bw) / 2
        bh = v / mx * h
        col = ORANGE if i == hi else color
        s.append(f'<rect x="{x:.1f}" y="{h - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" fill="{col}"/>')
        if labels:
            s.append(f'<text x="{x + bw/2:.1f}" y="{h + 11}" font-size="7" fill="#6c7a70" text-anchor="middle" font-family="P">{labels[i]}</text>')
    s.append("</svg>")
    return "".join(s)


def line_svg(vals, w=300, h=100, color=GREEN, fill=True, second=None):
    mn, mx = min(vals + (second or [])) * .9, max(vals + (second or [])) * 1.05
    def path(vs):
        return " ".join(f"{'M' if i == 0 else 'L'}{i * w / (len(vs) - 1):.1f} {h - (v - mn) / (mx - mn) * h:.1f}" for i, v in enumerate(vs))
    d = path(vals)
    s = [f'<svg viewBox="0 0 {w} {h}" width="100%" style="display:block">']
    for k in range(1, 4):
        s.append(f'<line x1="0" x2="{w}" y1="{h*k/4:.0f}" y2="{h*k/4:.0f}" stroke="#eef2ec"/>')
    if fill:
        s.append(f'<path d="{d} L{w} {h} L0 {h}Z" fill="{color}" fill-opacity=".12"/>')
    if second:
        s.append(f'<path d="{path(second)}" fill="none" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="4 3"/>')
    s.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.2" stroke-linejoin="round"/></svg>')
    return "".join(s)


def donut_svg(parts, size=90, label=""):
    r, c = 34, 2 * 3.14159 * 34
    off, s = 0, [f'<svg viewBox="0 0 100 100" width="{size}" height="{size}">']
    for val, col in parts:
        s.append(f'<circle cx="50" cy="50" r="{r}" fill="none" stroke="{col}" stroke-width="13" stroke-dasharray="{val/100*c:.1f} {c:.1f}" stroke-dashoffset="{-off/100*c:.1f}" transform="rotate(-90 50 50)"/>')
        off += val
    if label:
        s.append(f'<text x="50" y="55" text-anchor="middle" font-family="B" font-size="16" font-weight="700" fill="#12301f">{label}</text>')
    s.append("</svg>")
    return "".join(s)


def map_svg(key, w=260, h=170, plots=14):
    r = rng(key)
    s = [f'<svg viewBox="0 0 {w} {h}" width="100%" style="display:block;border-radius:6px;background:#dfeccf">']
    s.append(f'<path d="M0 {h*.7:.0f} C {w*.3:.0f} {h*.55:.0f}, {w*.6:.0f} {h*.95:.0f}, {w} {h*.75:.0f}" stroke="#9cc3cf" stroke-width="7" fill="none"/>')
    s.append(f'<path d="M{w*.15:.0f} 0 C {w*.25:.0f} {h*.4:.0f}, {w*.55:.0f} {h*.35:.0f}, {w*.7:.0f} {h}" stroke="#fff" stroke-width="3" fill="none"/>')
    for _ in range(plots):
        x, y = r.uniform(10, w - 50), r.uniform(10, h - 40)
        pw, ph = r.uniform(22, 44), r.uniform(16, 32)
        j = lambda: r.uniform(-5, 5)
        pts = f"{x+j():.0f},{y+j():.0f} {x+pw+j():.0f},{y+j():.0f} {x+pw+j():.0f},{y+ph+j():.0f} {x+j():.0f},{y+ph+j():.0f}"
        col = r.choice(["#2f8a4c", "#2f8a4c", "#6fae6a", ORANGE])
        s.append(f'<polygon points="{pts}" fill="{col}" fill-opacity=".35" stroke="{col}" stroke-width="1.4"/>')
    for _ in range(5):
        x, y = r.uniform(20, w - 20), r.uniform(20, h - 20)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="{ORANGE}" stroke="#fff" stroke-width="1.5"/>')
    s.append("</svg>")
    return "".join(s)


NAV_O1 = ["Overview", "Farmers", "Plots", "Field tasks", "Pruning", "Paclo application", "Flowering and fruit set", "Field visits", "Loans", "Loan recovery", "Officers", "Reports", "Settings"]


def app_shell(title, sub, body, nav=None, active=0, brand="OrchardOne", button="Export to Excel"):
    nav = nav or NAV_O1
    links = "".join(f'<a class="{"on" if i == active else ""}">{n}</a>' for i, n in enumerate(nav))
    return (f'<div class="app"><div class="side"><div class="logo"><i></i>{brand}</div>{links}</div>'
            f'<div class="main"><div class="top"><div><h1>{title}</h1><p>{sub}</p></div><span class="btn">{button}</span></div>{body}</div></div>')


# ---------------------------------------------------------------------------
# Screens
# ---------------------------------------------------------------------------
def scr_season(key="o1"):
    r = rng(key)
    k = kpis([("Farmers registered", "1,248", "1,176 active this season", 88), ("Plots", "2,615", "2,540 mapped", 96),
              ("Trees counted", "15,839", "per census", 70), ("Kg expected", "412,800", "from yield estimates", 62),
              ("Visits this week", "384", "by 12 officers", 74), ("Overdue tasks", "47", "needs follow up", 20)], 6)
    prog = "".join(f'<div class="prog"><span>{n}</span><span class="t"><i style="width:{a}%"></i><u style="width:{b}%"></u></span><span>{a}%</span></div>'
                   for n, a, b in [("Mango pruning", 86, 8), ("Fertiliser application", 74, 10), ("Paclo application", 51, 14),
                                   ("Flower induction", 22, 6), ("Fruit set check", 9, 2), ("Harvest", 0, 0)])
    body = k + f'<div class="grid2"><div class="card"><h4>Crop calendar progress <span>done and late, all regions</span></h4>{prog}</div><div class="card"><h4>Plot map <span>open full map</span></h4>{map_svg(key, 260, 132)}</div></div>'
    body += f'<div class="card" style="margin-top:8px"><h4>Live feed from the field <span>last 2 hours</span></h4><table><tr><th>Officer</th><th>Farmer</th><th>Activity</th><th>Time</th><th>Proof</th></tr>' + "".join(
        f'<tr><td>{o}</td><td>{f}</td><td>{a}</td><td>{t}</td><td><span class="pill">Photo and GPS</span></td></tr>'
        for o, f, a, t in [("Abena Owusu", "Kofi Mensah", "Paclo application", "10:42"), ("Yaw Boateng", "Ama Osei", "Flowering check", "10:15"), ("Esi Quaye", "Adoso Agro Farms", "Field visit", "09:58")]) + "</table></div>"
    return app_shell("Season overview", "Farmers, plots and field activities across all regions, updated as officers sync", body)


def scr_loans():
    k = kpis([("Disbursed", "GHS 352,000", "218 farmers", 100), ("Repaid", "GHS 214,300", "this season", 61), ("Recovery rate", "61%", "target 85%", 61),
              ("Outstanding", "GHS 137,700", "due at harvest", 39), ("Overdue", "GHS 22,900", "31 farmers", 15)], 5)
    body = k + f'<div class="grid2"><div class="card"><h4>Repayments collected per month <span>GHS</span></h4>{bars_svg([12,18,26,40,92,64,38,44,30,22,9], hi=4, labels=list("JFMAMJJASON")+[""] )}</div>' \
        f'<div class="card"><h4>Recent repayments</h4><table><tr><th>Farmer</th><th>Amount</th><th>Status</th></tr>' + "".join(
            f'<tr><td>{n}</td><td>GHS {a}</td><td><span class="pill {c}">{s}</span></td></tr>' for n, a, s, c in
            [("Kwame Asare", "1,050", "Paid", ""), ("Akosua Badu", "600", "Part paid", "o"), ("Kofi Mensah", "2,450", "Overdue", "r"), ("Yaa Agyei", "800", "Paid", ""), ("Mensah Farms", "4,200", "Part paid", "o")]) + "</table></div></div>"
    return app_shell("Loan recovery", "Input and cash loans, repayments and what is still outstanding", body, active=9)


def ph_home():
    rows = "".join(f'<div class="row"><i>{ic}</i><div><b>{t}</b><span>{s}</span></div><span class="pill {c}">{p}</span></div>' for ic, t, s, p, c in
                   [("P", "Paclo application", "Kofi Mensah, plot 3, 1.2 ha", "Overdue", "r"), ("F", "Flowering check", "Ama Osei, plot 1", "Today", ""), ("V", "Field visit", "Adoso Agro Farms, 3 plots", "Today", ""), ("L", "Loan follow up", "Akosua Badu, GHS 600", "This week", "o")])
    return f'''<div class="ph"><div class="sbar"><span>9:41</span><span>4G</span></div>
<div class="hd"><small>Good morning</small><h3>Abena Owusu <span class="pill o">Offline, 3 saved</span></h3>
<div class="chips"><div><b>6</b><span>Due today</span></div><div><b>2</b><span>Overdue</span></div><div><b>14</b><span>Done this week</span></div></div></div>
<div class="bd"><div class="tile2"><div class="kpi"><small>My farmers</small><b>86</b><div class="bar"><i style="width:80%"></i></div></div><div class="kpi"><small>My plots</small><b>154</b><div class="bar"><i style="width:65%"></i></div></div></div>
<div style="font:700 10px P;margin:2px 0 6px">Due today</div>{rows}</div>
<div class="nav"><b>Overview</b><span>Farmers</span><span>Plots</span><span>Tasks</span></div></div>'''


def ph_paclo():
    return f'''<div class="ph"><div class="sbar"><span>9:44</span><span>No service</span></div>
<div class="hd" style="padding-bottom:9px"><h3 style="margin:0">Paclo application</h3><small>Plot 3, Kofi Mensah, 1.2 ha</small></div>
<div class="bd"><div class="warn">No network. This form saves on the phone and sends later.</div>
<div class="tile2" style="margin-bottom:0"><div class="fld"><label>Date applied</label><div>11/12/2026</div></div><div class="fld"><label>Trees treated</label><div>118</div></div></div>
<div class="fld"><label>Product used</label><div>Paclobutrazol 25 SC</div></div>
<div class="fld"><label>Dose per tree (ml)</label><div>12</div></div>
<div class="fld"><label>Soil moisture</label><div class="seg" style="border:0;padding:0;background:none"><span>Dry</span><span class="on">Moist</span><span>Wet</span></div></div>
<div class="fld"><label>Photos</label><div class="tile2" style="border:0;padding:0;background:none;margin:0"><span style="height:38px;background:#cfe0c8;border-radius:6px;display:block"></span><span style="height:38px;background:#cfe0c8;border-radius:6px;display:block"></span></div></div>
<div class="fld"><label>Location</label><div>Inside plot boundary, accuracy 4 m</div></div></div>
<div class="save">Save task</div></div>'''


def ph_loan():
    return f'''<div class="ph"><div class="sbar"><span>9:50</span><span>No service</span></div>
<div class="hd" style="padding-bottom:9px"><h3 style="margin:0">Loan request</h3><small>Kofi Mensah, FM-0042, 3 plots</small></div>
<div class="bd"><div class="warn">No network. The request saves and sends later.</div>
<div class="kpi" style="margin-bottom:8px"><small>Current loan position</small><b>GHS 2,450</b><div class="bar"><i style="width:45%"></i></div><em>of GHS 5,500 limit</em></div>
<div class="fld"><label>Loan type</label><div class="seg" style="border:0;padding:0;background:none"><span class="on">Inputs</span><span>Cash</span><span>Equipment</span></div></div>
<div class="row"><div><b>Potassium nitrate, 25 kg</b><span>2 bags</span></div><b>GHS 1,050</b></div>
<div class="row"><div><b>Foliar fertiliser, 1 L</b><span>4 bottles</span></div><b>GHS 600</b></div>
<div class="row" style="background:{DARK};color:#fff;border:0"><div><b>Total requested</b></div><b>GHS 1,650</b></div>
<div class="fld"><label>Purpose</label><div>Flower induction inputs</div></div></div>
<div class="save">Submit for approval</div></div>'''


def ph_survey(title="Household survey", section="Section C: Farm practices"):
    return f'''<div class="ph"><div class="sbar"><span>10:12</span><span>4G</span></div>
<div class="hd" style="padding-bottom:9px"><h3 style="margin:0">{title}</h3><small>{section}, question 14 of 42</small></div>
<div class="bd"><div style="height:5px;background:#e6ece3;border-radius:4px;margin-bottom:10px"><div style="width:33%;height:100%;background:{GREEN};border-radius:4px"></div></div>
<div class="fld"><label>Respondent ID</label><div>GH-ER-0219</div></div>
<div class="fld"><label>Did you prune your trees this season?</label><div class="seg" style="border:0;padding:0;background:none"><span class="on">Yes</span><span>No</span><span>Not sure</span></div></div>
<div class="fld"><label>Area under mango (hectares)</label><div>2.4</div></div>
<div class="fld"><label>Main source of advice</label><div>Extension officer</div></div>
<div class="fld"><label>GPS location</label><div>5.8812, -0.4917, accuracy 5 m</div></div>
<div class="warn" style="background:#e3f1e6;color:{GREEN}">Consent recorded. Interview started 10:02.</div></div>
<div class="save">Next</div></div>'''


def ph_sms():
    msgs = [("in", "FARM ALERT: Dear Kofi, your delivery of 1,240 kg on 03 Dec was graded: Grade A 86%, Grade B 11%, Reject 3%. Thank you.", "08:14"),
            ("in", "Tip: harvest in the morning and keep fruit in shade to keep Grade A high.", "08:15"),
            ("in", "Reminder: farmer meeting at Koforidua office, Friday 10:00.", "Yesterday")]
    b = "".join(f'<div class="bub {d}">{t}<small>{tm}</small></div>' for d, t, tm in msgs)
    return f'''<div class="ph"><div class="sbar"><span>08:16</span><span>4G</span></div>
<div class="hd" style="padding-bottom:9px"><h3 style="margin:0">FARM ALERTS</h3><small>SMS</small></div>
<div class="bd" style="background:#eef2ec">{b}</div><div class="nav"><span>Text message</span></div></div>'''


def ph_kpi(title, big, sub, vals):
    return f'''<div class="ph"><div class="sbar"><span>9:41</span><span>4G</span></div>
<div class="hd"><small>{title}</small><h3>{big}</h3><small>{sub}</small></div>
<div class="bd"><div class="card" style="margin-bottom:8px"><h4>Trend</h4>{line_svg(vals, 200, 80)}</div>
<div class="card"><h4>By region</h4>{bars_svg([r for r in vals[:5]], 200, 70)}</div></div>
<div class="nav"><b>Home</b><span>Reports</span><span>Alerts</span></div></div>'''


def ph_site(name, color, tagline):
    return f'''<div class="ph" style="background:#fff"><div class="sbar"><span>9:41</span><span>4G</span></div>
<div style="padding:10px 12px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #eee"><b style="font:760 12px B">{name}</b><span style="font-size:14px">&#9776;</span></div>
<div style="padding:14px 12px"><div style="height:110px;border-radius:10px;background:linear-gradient(135deg,{color},#12301f)"></div>
<h2 style="font:780 18px/1.05 B;margin:10px 0 6px">{tagline}</h2><p style="font-size:9px;color:#555;margin-bottom:9px">Order online or chat with us on WhatsApp.</p>
<span class="btn" style="background:{color}">Order now</span><span class="btn" style="background:#25a35a;margin-left:5px">WhatsApp</span>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:7px;margin-top:12px"><div style="height:60px;border-radius:8px;background:#f3e7d6"></div><div style="height:60px;border-radius:8px;background:#e3efe0"></div></div></div></div>'''


def scr_dash(title, sub, key, labels=None):
    r = rng(key)
    v = [round(r.uniform(40, 100)) for _ in range(12)]
    v2 = [x * r.uniform(.8, 1.1) for x in v]
    k = kpis([(labels[0] if labels else "Total", f"{r.randint(1200, 9800):,}", "this season", r.randint(55, 95)),
              (labels[1] if labels else "On target", f"{r.randint(60, 96)}%", "vs plan", r.randint(55, 95)),
              (labels[2] if labels else "Average", f"{r.uniform(10, 16):.1f}", "per unit", r.randint(40, 90)),
              (labels[3] if labels else "Exceptions", str(r.randint(4, 60)), "to review", r.randint(10, 40))], 4)
    body = k + f'''<div class="grid2"><div class="card"><h4>Actual against forecast <span>last 12 weeks</span></h4>{line_svg(v, 300, 110, second=v2)}</div>
<div class="card"><h4>Share by category</h4><div style="display:flex;gap:10px;align-items:center">{donut_svg([(46, GREEN), (28, ORANGE), (16, "#6fae6a"), (10, "#c9d3c6")], 96, str(r.randint(60, 95)) + "%")}
<div style="font-size:8px;line-height:1.9"><div><span class="pill">A</span> 46%</div><div><span class="pill o">B</span> 28%</div><div><span class="pill">C</span> 16%</div><div><span class="pill r">D</span> 10%</div></div></div></div></div>
<div class="card" style="margin-top:8px"><h4>By area <span>sorted by variance</span></h4>{bars_svg([r.randint(20, 90) for _ in range(14)], 520, 70, hi=r.randint(0, 13))}</div>'''
    return app_shell(title, sub, body, nav=["Dashboard", "Planting", "Forcing", "Maturity", "Quality", "Intake", "Farmers", "Reports"], brand="Reports", button="Refresh data")


def scr_pipeline(title="Data pipeline"):
    src = [("SAP ERP", "deliveries, payments"), ("KoboCollect", "farmer surveys"), ("Cropin API", "plots and visits"), ("Weather API", "rain, temperature"), ("GIS", "plot boundaries")]
    boxes = "".join(f'<div class="card" style="margin-bottom:7px;padding:7px 9px"><b style="font-size:9.5px">{a}</b><div style="font-size:7.5px;color:#6c7a70">{b}</div></div>' for a, b in src)
    lines = "".join(f'<path d="M0 {16+i*41} C 60 {16+i*41}, 60 105, 120 105" stroke="{ORANGE}" stroke-width="1.6" fill="none" stroke-dasharray="4 3"/>' for i in range(5))
    body = f'''<div style="display:grid;grid-template-columns:28% 16% 22% 14% 20%;align-items:center">
<div>{boxes}</div><svg viewBox="0 0 120 210" width="100%">{lines}</svg>
<div class="card" style="background:{DARK};color:#fff;border:0;text-align:center;padding:14px 8px"><b style="font:700 12px B">Clean and join</b><div style="font-size:8px;color:#cfe0cf;margin-top:4px">validation, duplicates, standard schema</div>
<div style="display:flex;gap:4px;justify-content:center;margin-top:8px"><span class="pill">3,000+ rows</span><span class="pill o">12 fixed</span></div></div>
<svg viewBox="0 0 60 40" width="100%"><path d="M0 20H52" stroke="{GREEN}" stroke-width="2.5"/><path d="M48 14l8 6-8 6" fill="none" stroke="{GREEN}" stroke-width="2.5"/></svg>
<div class="card"><h4>Dashboard</h4>{bars_svg([40,62,55,78,70,90], 120, 60, hi=5)}</div></div>
<div class="card" style="margin-top:6px"><h4>Last runs <span>every day at 06:00</span></h4><table><tr><th>Run</th><th>Rows loaded</th><th>Duplicates removed</th><th>Status</th></tr>
<tr><td>Today 06:00</td><td>3,214</td><td>18</td><td><span class="pill">Success</span></td></tr><tr><td>Yesterday 06:00</td><td>3,190</td><td>9</td><td><span class="pill">Success</span></td></tr></table></div>'''
    return app_shell(title, "Five sources, one clean dataset, refreshed automatically", body, nav=["Pipelines", "Sources", "Schedules", "Quality checks", "Logs", "Settings"], brand="DataFlow", button="Run now")


def scr_erp(title="Farmer", rows=None):
    rows = rows or [("FM-0042", "Kofi Mensah", "Asuogyaman", "3", "Active"), ("FM-0043", "Ama Osei", "Akuapem North", "1", "Active"),
                    ("FM-0044", "Adoso Agro Farms", "Yilo Krobo", "5", "Active"), ("FM-0045", "Yaw Boateng", "Asuogyaman", "2", "Pending"),
                    ("FM-0046", "Akosua Badu", "Lower Manya", "2", "Active"), ("FM-0047", "Kwame Asare", "Akuapem North", "4", "Active"),
                    ("FM-0048", "Esi Quaye", "Yilo Krobo", "1", "Inactive"), ("FM-0049", "Mensah Farms", "Asuogyaman", "6", "Active")]
    tr = "".join(f'<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td><td><span class="pill {"o" if e_ == "Pending" else "r" if e_ == "Inactive" else ""}">{e_}</span></td></tr>' for a, b, c, d, e_ in rows)
    body = f'''<div style="display:flex;gap:6px;margin-bottom:8px"><span class="pill">Status: Active</span><span class="pill o">District: All</span><span class="pill">Crop: Mango</span></div>
<div class="card"><table><tr><th>ID</th><th>Name</th><th>District</th><th>Plots</th><th>Status</th></tr>{tr}</table></div>'''
    return app_shell(title, "ERPNext, custom Frappe module", body, nav=["Home", "Farmers", "Plots", "Crop cycles", "Input usage", "Stock", "Accounts", "Reports"], active=1, brand="ERPNext", button="+ Add Farmer")


def scr_site(name, color, tagline, items):
    cards = "".join(f'<div><i style="background:{c}"></i><b>{n}</b><span>{p}</span></div>' for n, p, c in items)
    return f'''<div class="site"><div class="nv"><b>{name}</b><div><span>Home</span><span>Shop</span><span>About</span><span>Careers</span><span>Contact</span></div></div>
<div class="hero"><div><h2>{tagline}</h2><p>Quality you can trust, delivered across Ghana. Order online, pay with mobile money, or chat with us on WhatsApp.</p>
<span class="btn" style="background:{color}">Shop now</span> <span class="btn" style="background:#25a35a">WhatsApp us</span></div>
<div class="img" style="background:linear-gradient(135deg,{color},#12301f)"></div></div><div class="cards">{cards}</div></div>'''


def scr_term():
    return '''<div class="term"><div class="d">george@fieldbridge-erp:~$</div>
<div><span class="g">$</span> sudo systemctl status nginx</div><div class="g">  Active: active (running) since Mon 2026-11-30</div>
<div><span class="g">$</span> docker ps --format "table {{.Names}}\\t{{.Status}}"</div>
<div>NAMES              STATUS</div><div>erpnext-backend    Up 12 days (healthy)</div><div>erpnext-db         Up 12 days (healthy)</div><div>erpnext-redis      Up 12 days</div>
<div><span class="g">$</span> sudo certbot renew --dry-run</div><div class="g">  Congratulations, all simulated renewals succeeded</div>
<div><span class="g">$</span> df -h /</div><div>/dev/sda1   50G   18G   32G  36% /</div>
<div><span class="g">$</span> ./backup.sh</div><div class="o">  Backup saved: site-2026-12-04.sql.gz (48 MB)</div><div class="o">  Uploaded to cloud storage</div>
<div><span class="g">$</span> <span style="background:#cfe0cf;color:#0f1512">&nbsp;</span></div></div>'''


def scr_slide(title, bullets):
    lis = "".join(f"<li>{b}</li>" for b in bullets)
    return f'''<div class="slide"><div><div style="font:700 9px P;color:{ORANGE};margin-bottom:6px">FieldBridge Analytics training</div><h2>{title}</h2><ul>{lis}</ul></div>
<div class="card" style="align-self:center"><h4>Visits by officer <span>this week</span></h4>{bars_svg([12, 18, 9, 22, 16, 14, 20], 220, 110, hi=3, labels=["AO", "YB", "EQ", "KA", "AB", "KM", "YA"])}</div></div>'''


def scr_sheet(title, cols, key, tabs):
    r = rng(key)
    head = "".join(f"<th>{c}</th>" for c in ["", *cols])
    rows = []
    hi = r.randint(2, 8)
    for i in range(1, 13):
        cells = [f"<th>{i}</th>"]
        for j, c in enumerate(cols):
            if j == 0:
                v = ["Week " + str(i), "Kofi Mensah", "Ama Osei", "Yaw Boateng"][0] if "Week" in c else f"{c[:3]} {i}"
                if c in ("Date",):
                    v = f"{i:02d}/11/2026"
                if c in ("Name", "Farmer", "Member"):
                    v = r.choice(["Kofi Mensah", "Ama Osei", "Yaw Boateng", "Akosua Badu", "Kwame Asare", "Esi Quaye", "Abena Owusu"])
            else:
                v = f"{r.randint(20, 9000):,}"
            cls = ' class="hi"' if (i == hi and j == len(cols) - 1) else ""
            cells.append(f"<td{cls}>{v}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    tabhtml = "".join(f'<span class="{"on" if i == 1 else ""}">{t}</span>' for i, t in enumerate(tabs))
    return f'''<div class="xl"><div class="rib">{title}<span>Home</span><span>Insert</span><span>Formulas</span><span>Data</span><span>View</span></div>
<div class="fx">fx  =SUMIFS(Data[Amount],Data[Week],$B$2,Data[Type],C$4)</div>
<div style="display:grid;grid-template-columns:1.5fr 1fr;gap:6px;padding:6px;flex:1;min-height:0">
<table><tr>{head}</tr>{"".join(rows)}</table>
<div style="display:grid;gap:6px;align-content:start"><div class="card"><h4>Week on week</h4>{bars_svg([r.randint(30, 90) for _ in range(8)], 200, 70, hi=7)}</div>
<div class="card"><h4>Year to date</h4>{line_svg([r.randint(30, 90) for _ in range(10)], 200, 60)}</div></div></div>
<div class="tabs">{tabhtml}</div></div>'''


def scr_analysis():
    reg = [("Rainfall (mm)", "0.214", "0.041", "<0.001"), ("Max temperature", "-0.538", "0.122", "<0.001"), ("Farm size (ha)", "0.087", "0.030", "0.004"),
           ("Pruned (1 = yes)", "0.162", "0.058", "0.006"), ("Extension visits", "0.049", "0.021", "0.020"), ("Constant", "2.913", "0.410", "<0.001")]
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in reg)
    pts = rng("scatter")
    dots = "".join(f'<circle cx="{x:.0f}" cy="{100 - (x * .6 + pts.gauss(0, 9)):.0f}" r="2.3" fill="{GREEN}" fill-opacity=".6"/>' for x in [pts.uniform(5, 150) for _ in range(70)])
    return f'''<div style="display:grid;grid-template-columns:1fr 1fr;height:100%;font-size:9px">
<div class="term" style="font-size:8.5px"><div class="d"># Yield model, 3 seasons, n = 1,184 plots</div>
<div><span class="g">&gt;</span> m &lt;- lm(log(yield) ~ rain + tmax + size + pruned + visits, data = plots)</div>
<div><span class="g">&gt;</span> summary(m)</div><div class="d">Residual standard error: 0.31 on 1178 df</div>
<div>Multiple R-squared: <span class="o">0.47</span>, Adjusted R-squared: <span class="o">0.46</span></div><div>F-statistic: 209.4 on 5 and 1178 DF, p &lt; 2.2e-16</div>
<div style="margin-top:8px"><span class="g">&gt;</span> ggplot(plots, aes(rain, yield)) + geom_point() + geom_smooth()</div></div>
<div style="background:#fff;padding:12px"><div class="card" style="margin-bottom:8px"><h4>Regression results <span>log yield</span></h4><table><tr><th>Variable</th><th>Coef.</th><th>SE</th><th>p</th></tr>{tr}</table></div>
<div class="card"><h4>Rainfall and yield</h4><svg viewBox="0 0 160 100" width="100%">{dots}<path d="M5 97 L150 10" stroke="{ORANGE}" stroke-width="2"/></svg></div></div></div>'''


def scr_mel():
    ind = [("Farmers trained", 420, 500), ("Women participants", 168, 200), ("Plots mapped", 1180, 1250), ("Adoption of pruning", 61, 75), ("Average yield increase", 18, 25)]
    rows = "".join(f'<div class="prog" style="grid-template-columns:40% 1fr 50px"><span>{n}</span><span class="t"><i style="width:{a/b*100:.0f}%"></i></span><span>{a:,} / {b:,}</span></div>' for n, a, b in ind)
    k = kpis([("Indicators on track", "9 of 12", "this quarter", 75), ("Surveys completed", "1,184", "of 1,250 sampled", 95), ("Data quality score", "96%", "back checks passed", 96), ("Reports due", "2", "donor and board", 30)], 4)
    body = k + f'<div class="grid2"><div class="card"><h4>Indicator progress <span>against year 1 targets</span></h4>{rows}</div><div class="card"><h4>Survey progress by district</h4>{bars_svg([88, 94, 76, 100, 82, 69], 220, 110, hi=3, labels=["ASU", "AKN", "YKR", "LMA", "NJU", "KWA"])}</div></div>'
    return app_shell("MEL indicator dashboard", "Programme results from field surveys, refreshed daily", body, nav=["Results", "Indicators", "Surveys", "Data quality", "Reports", "Settings"], brand="MEL Hub", button="Donor report")


def scr_map(title="Plot map"):
    body = f'''<div class="grid2" style="grid-template-columns:2fr 1fr"><div class="card" style="padding:5px">{map_svg(title, 420, 250, 26)}</div>
<div><div class="card" style="margin-bottom:7px"><h4>Selected plot</h4><table><tr><td>Plot</td><td><b>PL-1180</b></td></tr><tr><td>Farmer</td><td>Kofi Mensah</td></tr><tr><td>Area</td><td>1.24 ha</td></tr><tr><td>Crop</td><td>Mango, Keitt</td></tr><tr><td>Trees</td><td>118</td></tr></table></div>
<div class="card"><h4>Land cover change</h4>{line_svg([72, 70, 69, 66, 64, 63, 60, 58], 160, 60)}</div></div></div>'''
    return app_shell(title, "Boundaries walked with GPS, joined to farmer records", body, nav=["Map", "Layers", "Plots", "Forest cover", "Imagery", "Export"], brand="GeoView", button="Download layer")


def scr_receipt():
    items = [("Fertiliser NPK 15-15-15, 50 kg", "2", "520.00", "1,040.00"), ("Knapsack sprayer, 16 L", "1", "450.00", "450.00"), ("Pruning saw", "3", "85.00", "255.00")]
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in items)
    return f'''<div class="rcpt"><div style="display:flex;justify-content:space-between;align-items:flex-start"><div><h2>NICK-J ENTERPRISE</h2><div style="color:#6c7a70;font-size:8px">Agro inputs and general goods, Koforidua</div></div>
<div style="text-align:right"><b style="font:700 13px B;color:{ORANGE}">SALES RECEIPT</b><div style="font-size:8px">No. 000248<br>04 Dec 2026</div></div></div>
<div style="margin:12px 0;font-size:8.5px">Customer: <b>Kwame Asare</b> &nbsp; Phone: 024 000 0000</div>
<table><tr><th>Item</th><th>Qty</th><th>Unit price (GHS)</th><th>Amount (GHS)</th></tr>{tr}
<tr><td></td><td></td><td><b>Total</b></td><td><b>1,745.00</b></td></tr></table>
<div style="margin-top:12px;display:flex;justify-content:space-between;font-size:8.5px"><span>Paid by: Mobile money</span><span>Received by: ________</span></div>
<div style="margin-top:14px;text-align:center;color:#6c7a70;font-size:8px">Thank you for your business</div></div>'''


# ---------------------------------------------------------------------------
# Scenes: put screens into devices
# ---------------------------------------------------------------------------
def laptop(screen, left, top, width, ratio=.62):
    h = width * ratio
    return f'<div class="laptop" style="left:{left}px;top:{top}px;width:{width}px"><div class="lid"><div class="screen" style="height:{h:.0f}px">{screen}</div></div><div class="base"></div></div>'


def phone(screen, left, top, width, ratio=2.05):
    return f'<div class="phone" style="left:{left}px;top:{top}px;width:{width}px;height:{width*ratio:.0f}px"><div class="notch"></div><div class="screen">{screen}</div></div>'


def scene(parts, extra=""):
    return f'<div class="scene">{parts}{extra}</div>'


def lp_scene(W, H, screen, ph=None, tag=None, tag_cls=""):
    """Laptop with an optional phone in front, sized to the canvas."""
    lw = W * (.80 if ph else .86)
    lw = min(lw, (H * .78) / .66)
    left = (W - lw) / 2 - (W * .06 if ph else 0)
    top = (H - lw * .66) / 2 + 6
    out = laptop(screen, left, top, lw)
    if ph:
        pw = min(H * .36, W * .24)
        out += phone(ph, left + lw - pw * .55, H - pw * 2.05 - H * .05, pw)
    if tag:
        out += f'<span class="tag {tag_cls}" style="left:{left + 14:.0f}px;top:{max(10, top - 34):.0f}px">{tag}</span>'
    return scene(out)


def phones_scene(W, H, screens, tag=None):
    n = len(screens)
    pw = min(W / (n + .6), H / 2.25)
    gap = pw * .12
    total = n * pw + (n - 1) * gap
    out = ""
    for i, s in enumerate(screens):
        x = (W - total) / 2 + i * (pw + gap)
        y = (H - pw * 2.05) / 2 + (0 if i == n // 2 else pw * .12)
        out += phone(s, x, y, pw)
    if tag:
        out += f'<span class="tag" style="left:{(W - total) / 2:.0f}px;top:16px">{tag}</span>'
    return scene(out)


def tall_scene(W, H, screen, ph, tag=None, title=None):
    lw = W * .9
    out = laptop(screen, (W - lw) / 2, H * .2, lw)
    pw = W * .36
    out += phone(ph, W - pw - W * .07, H - pw * 2.05 - H * .04, pw)
    if title:
        out += f'<div class="headline" style="left:{W*.07:.0f}px;top:{H*.05:.0f}px;max-width:{W*.8:.0f}px">{title}</div>'
    return scene(out)


# ---------------------------------------------------------------------------
# What to render
# ---------------------------------------------------------------------------
SCREENS = os.path.join(HERE, "screens")


def shot(name):
    """A real screenshot of one of our live projects, embedded into a device screen."""
    import base64
    with open(os.path.join(SCREENS, name), "rb") as f:
        data = base64.b64encode(f.read()).decode()
    return f'<img src="data:image/jpeg;base64,{data}" style="width:100%;height:100%;object-fit:cover;object-position:top;display:block">'


def scr_weather():
    days = "".join(f'<div class="kpi" style="text-align:center"><small>{d}</small><b>{t}&deg;</b><em>{r}</em></div>' for d, t, r in
                   [("Mon", 31, "Sunny"), ("Tue", 30, "Showers"), ("Wed", 29, "Storms"), ("Thu", 30, "Cloudy"), ("Fri", 32, "Sunny"), ("Sat", 31, "Showers")])
    body = f'''<div class="grid2"><div class="card" style="background:{DARK};color:#fff;border:0"><div style="font-size:9px;color:#cfe0cf">Current weather, Koforidua</div>
<div style="font:780 44px B;margin:4px 0">29&deg;C</div><div style="font-size:10px">Partly cloudy, feels like 33&deg;C</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:10px;font-size:8.5px"><div>Wind<br><b>11 km/h</b></div><div>Humidity<br><b>78%</b></div><div>Pressure<br><b>1011 mb</b></div></div></div>
<div class="card"><h4>Rain chance <span>next 12 hours</span></h4>{bars_svg([10, 15, 30, 55, 70, 60, 35, 20, 10, 5, 5, 10], 220, 90, hi=4, color="#3b82c4")}</div></div>
<div class="kpis" style="grid-template-columns:repeat(6,1fr);margin-top:8px">{days}</div>
<div class="card"><h4>Temperature and humidity <span>this week</span></h4>{line_svg([29, 30, 31, 29, 28, 30, 32, 31], 520, 70, second=[70, 74, 78, 82, 80, 76, 72, 74])}</div>'''
    return app_shell("SkyPulse", "Weather for planning field work", body, nav=["Today", "Rain", "Wind", "Humidity", "UV", "Weekly"], brand="SkyPulse", button="Search town")


def project_scene(p, W=800, H=500):
    s, t = p["slug"], p["title"]
    cov = p["cover"]
    if s == "nick-j-enterprise-website":
        return lp_scene(W, H, shot("nick-j-enterprise-website.jpg"), shot("nick-j-enterprise-website-mobile.jpg"), "Live client website")
    if os.path.exists(os.path.join(SCREENS, s + ".jpg")):
        return lp_scene(W, H, shot(s + ".jpg"), None, "Live project")
    if s == "skypulse-weather":
        return lp_scene(W, H, scr_weather(), ph_kpi("Koforidua today", "29&deg;C", "Partly cloudy", [26, 27, 29, 31, 30, 28, 27]), "Live project")
    if s == "orchardone":
        return lp_scene(W, H, scr_season(s), ph_home(), "OrchardOne")
    if s == "farmer-sms-notification-system":
        return lp_scene(W, H, scr_pipeline("SMS alert flow"), ph_sms(), "2,000+ farmers")
    if s == "nick-j-enterprise-receipt":
        return lp_scene(W, H, scr_receipt(), None, "Branded receipt")
    if s == "church-finance-attendance-reports":
        return lp_scene(W, H, scr_sheet("Finance report (GHS)", ["Week", "Offering", "Tithe", "Expenses", "Balance"], s, ["Data", "Finance report", "Attendance", "Charts"]), None, "Weekly, monthly, yearly")
    if s in ("mango-clinic-website", "bagisto-ecommerce-platform"):
        nm = "Mango Clinic" if "mango" in s else "Your Store"
        return lp_scene(W, H, scr_site(nm, "#e07b1c" if "mango" in s else GREEN, "Fresh mango, grown right" if "mango" in s else "Shop local, pay with MoMo",
                                       [("Keitt mango", "Careers open", "#f3c58a"), ("Farm services", "Book a visit", "#cfe6c4"), ("Training", "Join us", "#e8d7f0")] if "mango" in s else
                                       [("Shea butter, 500 g", "GHS 45", "#f3e2c4"), ("Kente bag", "GHS 180", "#f1cdb2"), ("Honey, 1 L", "GHS 70", "#f6dc8a")]),
                        ph_site(nm, "#e07b1c" if "mango" in s else GREEN, "Fresh mango, grown right" if "mango" in s else "Shop local"), "Live website" if "mango" in s else "Online store")
    if s == "youth-employment-research":
        return lp_scene(W, H, scr_analysis(), ph_survey("Employer survey", "Section B: Recruitment"), "Policy research")
    if s == "climate-yield-forecasting":
        return lp_scene(W, H, scr_analysis(), None, "R and Python models")
    if s in ("labour-turnout-report", "production-attendance-report", "data-exchange-programme"):
        cols = {"labour-turnout-report": ["Date", "Section", "Planned", "Present", "Turnout %"],
                "production-attendance-report": ["Name", "Mon", "Tue", "Wed", "Days"],
                "data-exchange-programme": ["Date", "Line", "Input kg", "Output kg", "Yield %"]}[s]
        tabs = {"labour-turnout-report": ["Data", "Report", "Print"], "production-attendance-report": ["Data", "Weekly report"],
                "data-exchange-programme": ["Daily", "Weekly", "Staff schedule"]}[s]
        return lp_scene(W, H, scr_sheet(t, cols, s, tabs), None, "Excel automation")
    if s == "mango-forecast-vs-actual":
        return lp_scene(W, H, scr_sheet("Forecast vs actual (kg)", ["Farmer", "2024", "2025", "2026", "Variance"], s, ["Dashboard", "Farmers", "Seasons"]), None, "3 seasons")
    if s == "erpnext-production-deployment":
        return lp_scene(W, H, scr_term(), None, "Google Cloud, Nginx, Docker, SSL")
    if s == "frappe-agribusiness-modules":
        return lp_scene(W, H, scr_erp("Farmer"), None, "Custom ERPNext modules")
    if s == "plot-registration-web-app":
        return lp_scene(W, H, scr_map("Plot registration"), ph_survey("Register plot", "Plot details"), "Field web app")
    if s in ("agriintel-africa", "ghana-forestry-watch"):
        return lp_scene(W, H, scr_map("Forest cover" if "forestry" in s else "Food security map"), None, "Live demo")
    if s in ("triennial-supplier-assessment", "farmer-surveys-enumerator-training", "mango-field-pricing-report"):
        return lp_scene(W, H, scr_mel(), ph_survey("Supplier assessment" if "supplier" in s else "Farmer survey", "Section C: Farm practices"), "Field data")
    if s in ("multi-source-etl-pipeline", "weekly-visit-summary-automation"):
        return lp_scene(W, H, scr_pipeline("Weekly visit report" if "weekly" in s else "Three country pipeline"), ph_kpi("Visits this week", "312", "Pineapple, Ghana", [40, 52, 48, 61, 58, 70, 75]) if "weekly" in s else None, "Automated")
    if cov == "chart" or True:
        labels = {"pineapple-production-dashboard": ["Plants forced", "Maturity on time", "Avg Brix", "Quality flags"],
                  "pineapple-quality-analysis": ["Fruit checked", "Within spec", "Avg Brix", "Defects"],
                  "leadership-power-bi-dashboards": ["Farmers", "Delivered on plan", "Avg grade", "Open issues"],
                  "fao-ghana-maize-dashboard": ["Tonnes (000)", "Yield vs 1990", "t per ha", "Regions"],
                  "crop-yield-prediction-app": ["Predictions", "Model accuracy", "t per ha", "Inputs"]}.get(s)
        return lp_scene(W, H, scr_dash(t, "Built for management review", s, labels), None, None)


def photo_scenes():
    """File name -> (width, height, html)."""
    P = {}
    P["field-team.jpg"] = (600, 750, phones_scene(600, 750, [ph_home(), ph_paclo(), ph_loan()], "Works with no network"))
    P["training-session.jpg"] = (900, 600, lp_scene(900, 600, scr_slide("Reading your field dashboard", ["Find late tasks in under a minute", "Filter by officer, district and crop", "Export the weekly report to Excel", "Spot data quality problems early"]), None, "Hands on training"))
    P["industry-agriculture.jpg"] = (1200, 515, lp_scene(1200, 515, scr_season("ind-agri"), ph_home(), "Outgrower schemes"))
    P["industry-ngo.jpg"] = (1200, 515, lp_scene(1200, 515, scr_mel(), ph_survey(), "Programme results"))
    P["industry-research.jpg"] = (1200, 515, lp_scene(1200, 515, shot("ghana-agricultural-decision-support.jpg"), ph_survey("Research survey", "Module 2"), "Research and public data"))
    P["industry-sme.jpg"] = (1200, 515, lp_scene(1200, 515, shot("nick-j-enterprise-website.jpg"), shot("nick-j-enterprise-website-mobile.jpg"), "Client website: Nick-J Enterprise"))
    P["orchardone-hero.jpg"] = (900, 600, lp_scene(900, 600, scr_season("oo"), ph_home(), "OrchardOne"))
    P["orchardone-field.jpg"] = (900, 600, phones_scene(900, 600, [ph_home(), ph_paclo(), ph_loan()], "Field officer app"))
    P["orchardone-portal.jpg"] = (900, 600, lp_scene(900, 600, scr_loans(), None, "Management web portal"))
    svc = {
        "research-surveys-mel": (scr_mel(), ph_survey(), "Surveys and MEL"),
        "data-analytics-bi": (shot("ghana-agricultural-decision-support.jpg"), ph_kpi("Deliveries today", "18.4 t", "Grade A 84%", [30, 42, 38, 51, 60, 58, 72]), "Dashboards"),
        "data-engineering-automation": (scr_pipeline(), ph_sms(), "Automation"),
        "erp-systems": (scr_erp(), ph_kpi("Stock value", "GHS 84,210", "3 warehouses", [60, 58, 64, 70, 66, 72, 75]), "ERPNext"),
        "custom-software": (scr_season("svc-cs"), ph_paclo(), "Hosted online or on your server"),
        "website-development": (shot("nick-j-enterprise-website.jpg"), shot("nick-j-enterprise-website-mobile.jpg"), "Websites"),
        "cloud-devops": (scr_term(), ph_kpi("Server uptime", "99.9%", "last 30 days", [99, 100, 99.8, 100, 100, 99.9, 100]), "Cloud and DevOps"),
        "gis-geospatial": (scr_map(), ph_survey("Walk boundary", "Plot PL-1180"), "GIS"),
        "training-capacity-building": (scr_slide("Power BI for agronomy teams", ["Connect to the weekly visit data", "Build a page in 20 minutes", "Share safely with managers", "Read trends, not just totals"]), ph_kpi("Quiz score", "92%", "18 participants", [60, 68, 75, 80, 86, 90, 92]), "Training"),
    }
    for slug, (scr, ph, tag) in svc.items():
        P[f"service-{slug}.jpg"] = (600, 750, tall_scene(600, 750, scr, ph, tag, C.SERVICES[[s["slug"] for s in C.SERVICES].index(slug)]["name"]))
    return P


async def render_all(only=None):
    from playwright.async_api import async_playwright
    from PIL import Image
    os.makedirs(PHOTOS, exist_ok=True)
    os.makedirs(PROJECTS, exist_ok=True)
    jobs = []
    for fn, (w, h, html) in photo_scenes().items():
        if fn not in KEEP:
            jobs.append((os.path.join(PHOTOS, fn), w, h, html))
    for p in C.PROJECTS:
        jobs.append((os.path.join(PROJECTS, p["slug"] + ".jpg"), 800, 500, project_scene(p)))
    if only:
        jobs = [j for j in jobs if any(o in j[0] for o in only)]
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(device_scale_factor=2)
        for path, w, h, html in jobs:
            await pg.set_viewport_size({"width": w, "height": h})
            await pg.set_content(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html}</body></html>")
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(80)
            tmp = path + ".png"
            await pg.screenshot(path=tmp)
            Image.open(tmp).convert("RGB").save(path, "JPEG", quality=84, optimize=True, progressive=True)
            os.remove(tmp)
            print("made", os.path.relpath(path, SRC))
        await b.close()


if __name__ == "__main__":
    asyncio.run(render_all(sys.argv[1:] or None))
