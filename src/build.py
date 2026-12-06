# -*- coding: utf-8 -*-
"""
Builds the FieldBridge Analytics website into ../dist

    python3 build.py

No extra packages are needed. Upload everything inside dist/ to your host's
public folder (public_html, www or htdocs).
"""
import html
import json
import os
import shutil
from datetime import date

import content as C
import graphics as G

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(os.path.dirname(HERE), "docs")   # GitHub Pages publishes this folder
STATIC = os.path.join(HERE, "static")
TODAY = date.today().isoformat()

e = lambda s: html.escape(str(s), quote=True)
SVC = {s["slug"]: s for s in C.SERVICES}
IND = {i["slug"]: i for i in C.INDUSTRIES}
PROJECTS = [p for p in C.PROJECTS if p.get("publish", True)]
# Our own products and live projects first, work done in employment after them
PROJECTS.sort(key=lambda p: (p["client"] == getattr(C, "EXPORTER", ""), not p.get("featured"), p["status"] != "Live"))
PRJ = {p["slug"]: p for p in PROJECTS}
PAGES = []  # for sitemap
BASE = "/" + C.SITE["url"].split("://", 1)[1].split("/", 1)[1].strip("/") + "/" if C.SITE["url"].count("/") > 2 else "/"
PHOTO_DIR = os.path.join(STATIC, "img", "photos")


def countries_all():
    seen = []
    for p in PROJECTS:
        for c in p["countries"]:
            if c not in seen:
                seen.append(c)
    return seen


def slugify(s):
    out = "".join(ch.lower() if ch.isalnum() else "-" for ch in s.replace("ô", "o").replace("'", ""))
    while "--" in out:
        out = out.replace("--", "-")
    return out.strip("-")


def photo(path, kind, key, cls="photo photo--std", cap="", alt=""):
    """Photo slot. Shows img/photos/<path> when you add it, a designed graphic until then."""
    capt = f'<p class="cap">{e(cap)}</p>' if cap else ""
    label = f' role="img" aria-label="{e(alt)}"' if alt else ' aria-hidden="true"'
    real = find_photo(path)
    if real:
        src = f"img/photos/{real}"
    else:
        src = f"img/fallback/{key}.svg"
        os.makedirs(os.path.join(DIST, "img", "fallback"), exist_ok=True)
        with open(os.path.join(DIST, src), "w", encoding="utf-8") as f:
            f.write(G.fallback_svg(kind, key))
    return f'<div class="{cls}"{label} style="background-image:url(\'{{R}}{src}\')">{capt}</div>'


IMG_EXT = (".jpg", ".jpeg", ".webp", ".png")


def find_image(folder, name):
    """Find an image you added, ignoring upper or lower case and the file type (jpg, jpeg, webp, png)."""
    if not os.path.isdir(folder):
        return None
    stem = os.path.splitext(name)[0].lower()
    for fn in sorted(os.listdir(folder)):
        s, ext = os.path.splitext(fn)
        if s.lower() == stem and ext.lower() in IMG_EXT:
            return fn
    return None


def find_photo(name):
    return find_image(PHOTO_DIR, name)


PROJECT_IMG_DIR = os.path.join(STATIC, "img", "projects")
GALLERY_DIR = os.path.join(STATIC, "img", "gallery")


def gallery_files():
    if not os.path.isdir(GALLERY_DIR):
        return []
    return sorted(f for f in os.listdir(GALLERY_DIR) if os.path.splitext(f)[1].lower() in IMG_EXT)


def project_cover(p, title=""):
    """Your photo for the project if you added one to img/projects/<slug>.jpg, otherwise the drawn cover."""
    fn = find_image(PROJECT_IMG_DIR, p["slug"])
    if fn:
        alt = f' role="img" aria-label="{e(title)}"' if title else ' aria-hidden="true"'
        return f'<div class="photo-fill"{alt} style="background-image:url(\'{{R}}img/projects/{fn}\')"></div>'
    return G.cover(p["cover"], p["slug"], title)


def caption_from(fn):
    s = os.path.splitext(fn)[0].replace("_", " ").replace("-", " ").strip()
    s = " ".join(s.split())
    return s[:1].upper() + s[1:] if s else ""


def copy_images(sub):
    """Copy images into the website. Large photos are resized and compressed when Pillow is installed."""
    src = os.path.join(STATIC, "img", sub)
    dst = os.path.join(DIST, "img", sub)
    os.makedirs(dst, exist_ok=True)
    if not os.path.isdir(src):
        return
    try:
        from PIL import Image, ImageOps
    except ImportError:
        Image = None
    for fn in os.listdir(src):
        sp, dp = os.path.join(src, fn), os.path.join(dst, fn)
        ext = os.path.splitext(fn)[1].lower()
        if ext not in IMG_EXT:
            continue
        if Image is None or ext == ".webp":
            shutil.copy(sp, dp)
            continue
        try:
            im = ImageOps.exif_transpose(Image.open(sp))
            im.thumbnail((2400, 2400))
            if ext in (".jpg", ".jpeg"):
                im.convert("RGB").save(dp, "JPEG", quality=82, optimize=True, progressive=True)
            else:
                im.save(dp, optimize=True)
        except Exception:
            shutil.copy(sp, dp)


def status_chip(s):
    cls = {"Live": "chip--live", "In progress": "chip--wip"}.get(s, "chip--status")
    return f'<span class="chip {cls}">{e(s)}</span>'


# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------
NAV = [("Services", "services/"), ("OrchardOne", "orchardone/"), ("Work", "work/"), ("Solutions", "solutions/"),
       ("Industries", "industries/"), ("About", "about/")]


def header(current):
    links = []
    for label, href in NAV:
        cur = ' aria-current="page"' if current == href.strip("/") else ""
        links.append(f'<a href="{{R}}{href}"{cur}>{label}</a>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{{R}}">{G.logo()}<span><b>FieldBridge</b><small>Analytics</small></span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav id="site-nav" class="nav" aria-label="Main">
      {"".join(links)}
      <a class="btn btn--primary" href="{{R}}contact/">Book a call</a>
    </nav>
  </div>
</header>'''


def footer():
    S = C.SITE
    gallery_link = '<li><a href="{R}gallery/">Gallery</a></li>' if gallery_files() else ""
    svc = "".join(f'<li><a href="{{R}}services/{s["slug"]}/">{e(s["name"])}</a></li>' for s in C.SERVICES)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="{{R}}">{G.logo()}<span><b>FieldBridge</b><small>Analytics</small></span></a>
        <p>Data systems for agriculture, development programmes and growing businesses in Ghana and West Africa.</p>
        <p>{e(S["city"])}<br><a href="mailto:{e(S["email"])}">{e(S["email"])}</a><br><a href="tel:+{S["phone_raw"]}">{e(S["phone"])}</a><br><a href="tel:+{S["phone2_raw"]}">{e(S["phone2"])}</a></p>
      </div>
      <div><h2>Services</h2><ul>{svc}</ul></div>
      <div><h2>Company</h2><ul>
        <li><a href="{{R}}orchardone/">OrchardOne</a></li><li><a href="{{R}}about/">About</a></li><li><a href="{{R}}work/">Work</a></li>
        <li><a href="{{R}}solutions/">Solutions</a></li><li><a href="{{R}}industries/">Industries</a></li>
        <li><a href="{{R}}tools/">Tools and technology</a></li><li><a href="{{R}}demos/">Open data and demos</a></li>{gallery_link}
        <li><a href="{{R}}insights/">Insights</a></li><li><a href="{{R}}contact/">Contact</a></li></ul></div>
      <div><h2>Elsewhere</h2><ul>
        <li><a href="{e(S["linkedin"])}" rel="noopener">LinkedIn</a></li>
        <li><a href="{e(S["github"])}" rel="noopener">GitHub</a></li>
        <li><a href="https://wa.me/{S["phone_raw"]}" rel="noopener">WhatsApp</a></li>
        <li><a href="{{R}}privacy/">Privacy policy</a></li><li><a href="{{R}}terms/">Terms of service</a></li>
        <li><a href="{{R}}cookies/">Cookie policy</a></li></ul></div>
    </div>
    <div class="foot-base"><span>&copy; {date.today().year} FieldBridge Analytics. Accra, Ghana.</span><span>Working in Ghana, Côte d'Ivoire, Burkina Faso and across West Africa.</span></div>
  </div>
</footer>
<a class="wa-float" href="https://wa.me/{S["phone_raw"]}" aria-label="Chat with us on WhatsApp" rel="noopener">{G.wa_icon()}</a>'''


def page(path, title, desc, body, current="", jsonld=None, crumbs=None, og_type="website"):
    """path like 'work/abc/' or '' for home. Writes dist/<path>index.html"""
    depth = path.count("/")
    R = "../" * depth
    S = C.SITE
    url = f'{S["url"]}/{path}'
    full_title = title if path == "" else f"{title} | FieldBridge Analytics"
    ld = [{
        "@context": "https://schema.org", "@type": "ProfessionalService", "name": S["name"],
        "url": S["url"] + "/", "email": S["email"], "telephone": S["phone"], "description": S["description"],
        "logo": S["url"] + "/img/brand/logo-512.png", "image": S["url"] + "/img/og-image.png",
        "address": {"@type": "PostalAddress", "addressLocality": "Accra", "addressCountry": "GH"},
        "areaServed": ["Ghana", "Côte d'Ivoire", "Burkina Faso", "West Africa"],
        "founder": {"@type": "Person", "name": "George Kumah"},
        "sameAs": [S["linkedin"], S["github"]],
    }]
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": S["url"] + "/"}]
        for i, (name, href) in enumerate(crumbs, start=2):
            items.append({"@type": "ListItem", "position": i, "name": name, "item": f'{S["url"]}/{href}'})
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if jsonld:
        ld.append(jsonld)
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(url)}">
<meta name="theme-color" content="#0b1a12">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="FieldBridge Analytics">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(S["url"])}/img/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R}img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{R}img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{R}img/apple-touch-icon.png">
<link rel="manifest" href="{R}site.webmanifest">
<link rel="preload" href="{R}fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{R}fonts/publicsans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{R}css/style.css">
{ld_html}
</head>
<body>
{header(current)}
<main id="main">
{body}
</main>
{footer()}
<script src="{R}js/main.js" defer></script>
</body>
</html>
'''
    doc = doc.replace("{R}", R)
    out = os.path.join(DIST, path, "index.html") if path else os.path.join(DIST, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    PAGES.append(path)


def crumbs_html(items):
    parts = ['<a href="{R}">Home</a>']
    for name, href in items[:-1]:
        parts.append(f'<a href="{{R}}{href}">{e(name)}</a>')
    parts.append(f'<span aria-current="page">{e(items[-1][0])}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(parts) + "</nav>"


BG_GRAD = "linear-gradient(90deg,rgba(8,20,13,.94) 0%,rgba(8,20,13,.82) 45%,rgba(8,20,13,.55) 100%),linear-gradient(180deg,rgba(8,20,13,.15),rgba(11,26,18,.95))"
PAGE_BG = {
    "services/": "bg-forest-aerial.jpg", "work/": "bg-forest-mist.jpg", "industries/": "bg-industrial.jpg",
    "about/": "bg-adomi-river.jpg", "contact/": "bg-field-pond.jpg", "solutions/": "bg-forest-canopy.jpg",
    "tools/": "bg-forest-canopy.jpg", "demos/": "bg-forest-mist.jpg", "insights/": "bg-forest-aerial.jpg", "gallery/": "bg-field-pond.jpg",
}


def page_head(title, lead, crumbs, extra=""):
    bg = PAGE_BG.get(crumbs[0][1]) if crumbs else None
    if bg and os.path.exists(os.path.join(STATIC, "img", "bg", bg)):
        return f'''<section class="page-head has-bg" style="background-image:{BG_GRAD},url('{{R}}img/bg/{bg}')"><div class="wrap">
{crumbs_html(crumbs)}
<h1>{e(title)}</h1>
<p class="lead">{e(lead)}</p>{extra}
</div></section>'''
    return f'''<section class="page-head"><div class="wrap">
{crumbs_html(crumbs)}
<h1>{e(title)}</h1>
<p class="lead">{e(lead)}</p>{extra}
</div></section>'''


def cta(title="Got a data problem? Let's talk.", text="Send a short note about what you are working on. We reply within one working day with honest advice, even if we are not the right fit."):
    return f'''<section class="band band--tight"><div class="wrap"><div class="cta">
<div><h2>{e(title)}</h2><p>{e(text)}</p></div>
<div class="btn-row"><a class="btn btn--dark" href="{{R}}contact/">Book a discovery call</a></div>
</div></div></section>'''


def tile(p, feature=False):
    svc_names = [SVC[s]["name"] for s in p["services"]][:1]
    chips = status_chip(p["status"]) + "".join(f'<span class="chip">{e(c)}</span>' for c in p["countries"][:2])
    cls = "tile tile--feature" if feature else "tile"
    attrs = (f' data-project data-service="{" ".join(p["services"])}" data-industry="{" ".join(p["industries"])}"'
             f' data-country="{" ".join(slugify(c) for c in p["countries"])}" data-tool="{" ".join(p["tools"])}"')
    return f'''<a class="{cls}" href="{{R}}work/{p["slug"]}/"{attrs}>
<div class="cover">{project_cover(p)}</div>
<div class="body"><span class="kind">{e(svc_names[0])}</span><h3>{e(p["title"])}</h3><p>{e(p["summary"])}</p><div class="meta">{chips}</div></div>
</a>'''


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
def dashboard():
    """Sample farm dashboard shown in the hero. Figures are illustrative."""
    pts = [62, 58, 66, 61, 70, 74, 69, 78, 83, 80, 86]
    w, h = 300, 110
    xy = [(i * w / (len(pts) - 1), h - (v - 50) / 40 * h) for i, v in enumerate(pts)]
    line = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in xy)
    area = line + f" L{w} {h} L0 {h} Z"
    donut, off = [], 0
    for val, col in [(46, "#b7e05a"), (28, "#f39a35"), (16, "#6fae6a"), (10, "#a9bca8")]:
        donut.append(f'<circle cx="50" cy="50" r="38" fill="none" stroke="{col}" stroke-width="14" stroke-dasharray="{val*2.388:.1f} 238.8" stroke-dashoffset="{-off*2.388:.1f}" transform="rotate(-90 50 50)"/>')
        off += val
    return f'''<div class="dash" role="img" aria-label="Sample farm dashboard with field health score, plots mapped, farmer visits, a soil moisture trend and crop mix">
  <div class="dash-top"><div><b>Field health overview</b><br><span>Pineapple and mango outgrowers, sample data</span></div><span class="dash-live">Live sync</span></div>
  <div class="dcard dk"><small>Plots mapped</small><strong>1,248</strong><em>+86 this month</em></div>
  <div class="dcard dk"><small>Farmer visits</small><strong>312</strong><em>this week</em></div>
  <div class="dcard dg">
    <svg viewBox="0 0 100 100" width="96" height="96" aria-hidden="true"><circle cx="50" cy="50" r="40" fill="none" stroke="rgba(255,255,255,.1)" stroke-width="10"/>
    <circle class="g-arc" cx="50" cy="50" r="40" fill="none" stroke="#b7e05a" stroke-width="10" stroke-linecap="round" transform="rotate(-90 50 50)"/>
    <text x="50" y="50" text-anchor="middle" font-family="Bricolage, sans-serif" font-size="26" font-weight="760" fill="#eef4ea">86</text>
    <text x="50" y="66" text-anchor="middle" font-family="Public Sans, sans-serif" font-size="9" fill="#a9bca8">Good</text></svg>
    <small style="margin:.2rem 0 0">Data quality score</small></div>
  <div class="dcard dl"><small>Soil moisture trend, percent</small>
    <svg viewBox="0 -6 {w} {h + 12}" aria-hidden="true"><defs><linearGradient id="dash-area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b7e05a" stop-opacity=".35"/><stop offset="1" stop-color="#b7e05a" stop-opacity="0"/></linearGradient></defs>
    <path d="M0 {h*.33:.0f}H{w}M0 {h*.66:.0f}H{w}" stroke="rgba(255,255,255,.08)"/>
    <path d="{area}" fill="url(#dash-area)"/><path class="l-path" d="{line}" fill="none" stroke="#b7e05a" stroke-width="2.5" stroke-linejoin="round"/>
    <circle cx="{xy[-1][0]:.0f}" cy="{xy[-1][1]:.0f}" r="4.5" fill="#0b1a12" stroke="#b7e05a" stroke-width="2.5"/></svg></div>
  <div class="dcard dk" style="grid-column:span 2"><small>Avg Brix at intake</small><strong>13.6</strong><em>target 12 or more</em></div>
  <div class="dcard dd"><small>Crop mix by area</small>
    <div style="display:flex;gap:.9rem;align-items:center"><svg viewBox="0 0 100 100" width="84" height="84" aria-hidden="true" style="flex:none">{"".join(donut)}</svg>
    <div class="legend"><span><i style="background:#b7e05a"></i>MD2</span><span><i style="background:#f39a35"></i>Mango</span><span><i style="background:#6fae6a"></i>Smooth Cayenne</span><span><i style="background:#a9bca8"></i>Other</span></div></div></div>
  <div class="dcard dm"><small>SMS alerts sent</small><strong>2,000+</strong><em>grade results to farmers</em>
    <div style="display:flex;gap:4px;align-items:flex-end;height:34px;margin-top:.6rem">{"".join(f'<span style="flex:1;height:{v}%;background:{"#b7e05a" if i==6 else "rgba(183,224,90,.35)"};border-radius:3px"></span>' for i, v in enumerate([40,55,48,70,62,80,95]))}</div></div>
  <p class="dash-note">Sample dashboard. Your figures, your fields, your tools.</p>
</div>'''


def build_home():
    S = C.SITE
    ledger = "".join(f"<div><b>{e(n)}</b><span>{e(t)}</span></div>" for n, t in C.STATS)
    svc = "".join(
        f'<li><a href="{{R}}services/{s["slug"]}/">{G.icon(s["icon"])}<h3>{e(s["name"])}</h3><p>{e(s["short"])}</p><span class="go">View service</span></a></li>'
        for s in C.SERVICES)
    steps = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in C.PROCESS)
    feat = [p for p in PROJECTS if p.get("featured")]
    work = tile(feat[0], feature=True) + "".join(tile(p) for p in feat[1:5])
    ind = "".join(
        f'<a class="tile" href="{{R}}industries/{i["slug"]}/">{photo(i["photo"], i["fb"], "ind-" + i["slug"], "cover", alt=i["name"])}'
        f'<div class="body"><h3>{e(i["name"])}</h3><p>{e(i["short"])}</p></div></a>' for i in C.INDUSTRIES)
    tools_line = ", ".join(C.TOOLS[t] for t in ["kobocollect", "surveycto", "power-bi", "python", "r", "stata", "erpnext", "gcp", "qgis"])
    demos = "".join(
        f'<a class="tile" href="{e(d["url"])}" rel="noopener"><div class="cover">{G.cover(d["cover"], "demo-" + d["project"])}</div>'
        f'<div class="body"><h3>{e(d["name"])}</h3><p>{e(d["text"])}</p><div class="meta"><span class="chip chip--live">{"View the source code" if "github.com" in d["url"] else "Open the live demo"}</span></div></div></a>'
        for d in C.DEMOS[:3])
    body = f'''
<section class="hero" style="background-image:url('{{R}}img/bg/bg-adomi-aerial.jpg')"><div class="wrap">
  <div>
    <h1>From the plot<span class="line2">to the dashboard.</span></h1>
    <p class="lead">We help farms, programmes and businesses in West Africa collect good data, make sense of it, and run their work on systems that fit. Surveys, dashboards, software and websites, built by people who have done the fieldwork.</p>
    <div class="btn-row"><a class="btn btn--primary" href="{{R}}contact/">Book a discovery call</a><a class="btn btn--ghost" href="{{R}}work/">See our work</a></div>
    <div class="hero-note"><span>Ghana</span><span>Côte d'Ivoire</span><span>Burkina Faso</span></div>
  </div>
  {dashboard()}
</div></section>

<section class="band--tight" aria-label="Track record"><div class="wrap"><div class="ledger">{ledger}</div></div></section>

<section class="band"><div class="wrap">
  <div class="sec-head"><h2>What we do</h2><p>You can hire us for one piece or for the whole job. Either way, the person who designs your survey also understands the dashboard it feeds.</p></div>
  <ul class="svc-list">{svc}</ul>
</div></section>

<section class="band band--white"><div class="wrap split--even split" style="align-items:center">
  {photo("orchardone-hero.jpg", "erp", "oo-hero", "photo photo--std", alt="OrchardOne on a laptop and phone")}
  <div><span class="badge">Our product: OrchardOne</span>
  <h2 style="font-size:var(--s3)">Outgrower management, from field to harvest</h2>
  <p class="lead">One system for your farmers, plots, field officers, crop calendar and farmer loans. A web portal for managers and an offline app for the field.</p>
  <ul class="checks"><li>Farmers and plots with GPS boundaries</li><li>Offline app with photo and GPS proof</li><li>Farmer loans, approvals and recovery</li><li>Hosted by us, online, or on your own server</li></ul>
  <div class="btn-row"><a class="btn btn--primary" href="{{R}}orchardone/">See OrchardOne</a><a class="btn btn--ghost" href="{{R}}contact/?service=orchardone">Book a free demo</a></div></div>
</div></section>

<section class="band band--dark"><div class="wrap">
  <div class="sec-head"><h2>How a project runs</h2><p>We follow the path your data takes, from the farmer answering a question to the manager who has to decide something on Monday.</p></div>
  <ol class="process">{steps}</ol>
</div></section>

<section class="band"><div class="wrap">
  <div class="sec-head"><h2>Selected work</h2><p>A few things we have built. Most of them are live, so you can open them and click around.</p></div>
  <div class="grid grid--3">{work}</div>
  <p style="margin-top:2rem"><a class="btn btn--ghost" href="{{R}}work/">See all {len(PROJECTS)} projects</a></p>
</div></section>

<section class="band band--white"><div class="wrap field">
  {photo("field-team.jpg", "map", "field-team", "photo photo--tall", "Field team training on digital data collection", "Enumerators being trained on digital data collection")}
  <div>
    <blockquote><p>Most data problems start in the field and only get noticed in the office. We fix them where they start.</p><cite>George Kumah, founder</cite></blockquote>
    <p class="muted" style="margin-top:1.5rem">We speak English, Twi, Fante, Ga, Ahanta and Ewe, which makes a real difference in a farmer interview. We have trained more than 20 enumerators and field officers.</p>
    <a class="btn btn--ghost" href="{{R}}about/">About FieldBridge</a>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="sec-head"><h2>Who we work with</h2><p>Anyone whose work happens outside the office, and whose decisions happen inside it.</p></div>
  <div class="grid grid--4">{ind}</div>
</div></section>

<section class="band band--mist"><div class="wrap">
  <div class="sec-head"><h2>Try it yourself</h2><p>These are live. Open one, change a filter, download the data. It will tell you more about us than this page can.</p></div>
  <div class="grid grid--3">{demos}</div>
  <p style="margin-top:2rem" class="muted">Our tool stack includes {e(tools_line)} and more. <a href="{{R}}tools/">See every tool we use</a>.</p>
</div></section>
{cta()}
'''
    page("", "FieldBridge Analytics | Data systems for agriculture and development in West Africa", S["description"], body, current="")


def service_extra(s):
    if s["slug"] in ("custom-software", "erp-systems"):
        return hosting_block("Where your system runs")
    if s["slug"] == "website-development":
        return '''<section class="band band--white"><div class="wrap split--even split" style="align-items:center">
<div><img class="flyer" src="{R}img/brand/website-development-offer.jpg" alt="FieldBridge Analytics website development offer: upgrade your brand with a professional website at a low cost" width="1080" height="1080" loading="lazy"></div>
<div class="prose"><h2>Still selling only on WhatsApp, Instagram or TikTok?</h2>
<p>Social media is a good start, but customers search for you, compare you and decide whether to trust you. A website gives you a permanent address, your own business email and a place to show your products, prices and contact details.</p>
<ul class="checks"><li>Designed for phones first and fast on mobile data</li><li>WhatsApp, call and enquiry buttons on every page</li><li>Your domain, SSL and business email set up for you</li><li>Training so you can update your own content</li></ul>
<a class="btn btn--primary" href="{R}contact/?service=website-development">Get started</a></div>
</div></section>'''
    return ""


def build_services():
    rows = "".join(
        f'<li><a href="{{R}}services/{s["slug"]}/">{G.icon(s["icon"])}<h3>{e(s["name"])}</h3><p>{e(s["short"])}</p><span class="go">View service</span></a></li>'
        for s in C.SERVICES)
    body = page_head("Services", "What we can help you with. Pick one, or talk to us about the whole picture.", [("Services", "services/")]) + \
        f'<section class="band"><div class="wrap"><ul class="svc-list">{rows}</ul></div></section>' + cta()
    page("services/", "Services", "Research and MEL, analytics and BI, data engineering, ERPNext, custom software, website development, cloud, GIS and training in West Africa.", body, "services", crumbs=[("Services", "services/")])

    for s in C.SERVICES:
        projects = [p for p in PROJECTS if s["slug"] in p["services"]]
        tools = "".join(f'<li><a href="{{R}}work/?tool={t}">{e(C.TOOLS[t])}</a></li>' for t in s["tools"])
        dl = "".join(f"<li>{e(d)}</li>" for d in s["deliverables"])
        tiles = "".join(tile(p) for p in projects[:6])
        more = f'<p style="margin-top:2rem"><a class="btn btn--ghost" href="{{R}}work/?service={s["slug"]}">See all {len(projects)} projects for this service</a></p>' if len(projects) > 6 else ""
        sols = [x for x in C.SOLUTIONS if any(PRJ.get(pp) and s["slug"] in PRJ[pp]["services"] for pp in x["projects"])]
        sol_html = ""
        if sols:
            sol_html = "<h2>Ready made solutions</h2><ul>" + "".join(f'<li><a href="{{R}}solutions/#{x["slug"]}">{e(x["name"])}</a>: {e(x["short"])}</li>' for x in sols) + "</ul>"
        body = page_head(s["name"], s["short"], [("Services", "services/"), (s["name"], f'services/{s["slug"]}/')]) + f'''
<section class="band"><div class="wrap split">
  <div class="prose">
    <p class="lead" style="color:var(--ink)">{e(s["intro"])}</p>
    <h2>What we deliver</h2><ul class="checks">{dl}</ul>
    <h2>Who it is for</h2><p>{e(s["for"])}</p>
    {sol_html}
  </div>
  <aside>
    {photo("service-" + s["slug"] + ".jpg", "map" if s["icon"] == "map" else {"survey":"survey","chart":"chart","flow":"flow","erp":"erp","web":"web","cloud":"cloud","train":"survey","app":"erp"}[s["icon"]], "svc-" + s["slug"], "photo photo--tall", alt=s["name"])}
    <div class="toolgroups" style="grid-template-columns:1fr;margin-top:2rem"><div><h3>Tools we use for this</h3><ul>{tools}</ul></div></div>
  </aside>
</div></section>
{service_extra(s)}
<section class="band band--mist"><div class="wrap">
  <div class="sec-head"><h2>Related work</h2><p>Projects where we delivered this service.</p></div>
  <div class="grid grid--3">{tiles}</div>{more}
</div></section>
''' + cta(f'Talk to us about {s["name"].lower()}')
        ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "description": s["intro"],
              "provider": {"@type": "Organization", "name": "FieldBridge Analytics"}, "areaServed": "West Africa"}
        page(f'services/{s["slug"]}/', s["name"], s["short"] + " " + s["intro"][:110], body, "services", jsonld=ld,
             crumbs=[("Services", "services/"), (s["name"], f'services/{s["slug"]}/')])


def build_industries():
    cards = "".join(
        f'<a class="tile" href="{{R}}industries/{i["slug"]}/">{photo(i["photo"], i["fb"], "ind-" + i["slug"], "cover", alt=i["name"])}'
        f'<div class="body"><h3>{e(i["name"])}</h3><p>{e(i["short"])}</p></div></a>' for i in C.INDUSTRIES)
    body = page_head("Industries", "The kinds of organisations we work with most.", [("Industries", "industries/")]) + \
        f'<section class="band"><div class="wrap"><div class="grid grid--2">{cards}</div></div></section>' + cta()
    page("industries/", "Industries", "Agriculture and agribusiness, NGOs and development, research institutions, SMEs and community organisations.", body, "industries", crumbs=[("Industries", "industries/")])
    for i in C.INDUSTRIES:
        projects = [p for p in PROJECTS if i["slug"] in p["industries"]]
        probs = "".join(f"<li>{e(x)}</li>" for x in i["problems"])
        svcs = "".join(f'<li><a href="{{R}}services/{s}/">{G.icon(SVC[s]["icon"])}<h3>{e(SVC[s]["name"])}</h3><p>{e(SVC[s]["short"])}</p><span class="go">View service</span></a></li>' for s in i["services"])
        tiles = "".join(tile(p) for p in projects[:6])
        more = f'<p style="margin-top:2rem"><a class="btn btn--ghost" href="{{R}}work/?industry={i["slug"]}">See all {len(projects)} projects</a></p>' if len(projects) > 6 else ""
        body = page_head(i["name"], i["short"], [("Industries", "industries/"), (i["name"], f'industries/{i["slug"]}/')]) + f'''
<section class="band"><div class="wrap">
  {photo(i["photo"], i["fb"], "ind-" + i["slug"], "photo photo--wide", alt=i["name"])}
  <div class="split" style="margin-top:3rem">
    <div class="prose"><p class="lead" style="color:var(--ink)">{e(i["intro"])}</p></div>
    <div><h2 style="font-size:var(--s2)">Problems we solve</h2><ul class="checks">{probs}</ul></div>
  </div>
</div></section>
<section class="band band--white"><div class="wrap"><div class="sec-head"><h2>Services for this sector</h2></div><ul class="svc-list">{svcs}</ul></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><h2>Work in this sector</h2></div><div class="grid grid--3">{tiles}</div>{more}</div></section>
''' + cta()
        page(f'industries/{i["slug"]}/', i["name"], i["short"] + " " + i["intro"][:120], body, "industries",
             crumbs=[("Industries", "industries/"), (i["name"], f'industries/{i["slug"]}/')])


def build_work():
    def opts(pairs):
        return '<option value="">All</option>' + "".join(f'<option value="{e(v)}">{e(l)}</option>' for v, l in pairs)
    used_tools = sorted({t for p in PROJECTS for t in p["tools"]}, key=lambda t: C.TOOLS[t].lower())
    filters = f'''<form id="work-filters" class="filters" aria-label="Filter projects">
<div><label for="f-service">Service</label><select id="f-service" name="service">{opts([(s["slug"], s["name"]) for s in C.SERVICES])}</select></div>
<div><label for="f-industry">Industry</label><select id="f-industry" name="industry">{opts([(i["slug"], i["name"]) for i in C.INDUSTRIES])}</select></div>
<div><label for="f-country">Country</label><select id="f-country" name="country">{opts([(slugify(c), c) for c in countries_all()])}</select></div>
<div><label for="f-tool">Tool</label><select id="f-tool" name="tool">{opts([(t, C.TOOLS[t]) for t in used_tools])}</select></div>
<button class="btn btn--ghost" type="reset">Clear filters</button>
</form>'''
    tiles = "".join(tile(p) for p in PROJECTS)
    body = page_head("Work", f"{len(PROJECTS)} projects, from field surveys to live dashboards and websites. Use the filters to find what is closest to your problem.", [("Work", "work/")]) + f'''
<section class="band" style="padding-top:2.5rem"><div class="wrap">
{filters}
<p class="count" id="work-count" aria-live="polite">Showing {len(PROJECTS)} projects</p>
<div class="grid grid--3">{tiles}</div>
<div class="empty" id="work-empty"><p><strong>No project matches all these filters.</strong></p><p>Clear one of the filters, or <a href="{{R}}contact/">tell us what you need</a> and we will show you related work.</p></div>
<p class="muted" style="margin-top:2.5rem;max-width:70ch">Some projects were delivered as part of an employed role or under confidentiality. They are described without the client's name, internal figures or personal data.</p>
</div></section>''' + cta()
    page("work/", "Work and case studies", "Case studies in field surveys, dashboards, data pipelines, ERPNext, web development and GIS in Ghana and West Africa.", body, "work", crumbs=[("Work", "work/")])

    for p in PROJECTS:
        svcs = "".join(f'<a class="chip" href="{{R}}services/{s}/">{e(SVC[s]["name"])}</a>' for s in p["services"])
        tools = "".join(f'<a class="chip" href="{{R}}work/?tool={t}">{e(C.TOOLS[t])}</a>' for t in p["tools"])
        built = "".join(f"<li>{e(x)}</li>" for x in p["built"])
        res = "".join(f"<li>{e(x)}</li>" for x in p["results"])
        if p.get("link", "").startswith("../"):
            link = f'<a class="btn btn--primary" href="{e(p["link"])}">See the product page</a>'
        else:
            link = f'<a class="btn btn--primary" href="{e(p["link"])}" rel="noopener">Open the live project</a>' if p.get("link") else ""
        year = f'<div><dt>Year</dt><dd>{e(p["year"])}</dd></div>' if p.get("year") else ""
        related = [q for q in PROJECTS if q["slug"] != p["slug"] and set(q["services"]) & set(p["services"])][:3]
        body = f'''<section class="page-head"><div class="wrap">
{crumbs_html([("Work", "work/"), (p["title"], f'work/{p["slug"]}/')])}
<h1>{e(p["title"])}</h1>
<p class="lead">{e(p["summary"])}</p>
<div class="cover-hero">{project_cover(p, p["title"])}</div>
</div></section>
<section class="band"><div class="wrap split">
  <article class="prose">
    <h2>The challenge</h2><p>{e(p["challenge"])}</p>
    <h2>What we built</h2><ul class="checks">{built}</ul>
    <h2>Results</h2><ul class="result-list">{res}</ul>
  </article>
  <aside class="facts">
    <dl>
      <div><dt>Client</dt><dd>{e(p["client"])}</dd></div>
      <div><dt>Country</dt><dd>{e(", ".join(p["countries"]))}</dd></div>
      {year}
      <div><dt>Status</dt><dd>{status_chip(p["status"])}</dd></div>
      <div><dt>Services</dt><dd>{svcs}</dd></div>
      <div><dt>Tools</dt><dd>{tools}</dd></div>
    </dl>
    {link}
    <a class="btn btn--dark" href="{{R}}contact/">Ask about a similar project</a>
  </aside>
</div></section>
<section class="band band--mist"><div class="wrap"><div class="sec-head"><h2>Related projects</h2></div><div class="grid grid--3">{"".join(tile(q) for q in related)}</div></div></section>
''' + cta()
        ld = {"@context": "https://schema.org", "@type": "CreativeWork", "name": p["title"], "description": p["summary"],
              "creator": {"@type": "Organization", "name": "FieldBridge Analytics"}, "keywords": ", ".join(C.TOOLS[t] for t in p["tools"])}
        page(f'work/{p["slug"]}/', p["title"], p["summary"], body, "work", jsonld=ld,
             crumbs=[("Work", "work/"), (p["title"], f'work/{p["slug"]}/')])


def solution_button(x):
    if x.get("page"):
        return f'<div class="btn-row"><a class="btn btn--primary" href="{{R}}{x["page"]}">See {e(x["name"])}</a><a class="btn btn--ghost" href="{{R}}contact/?service={x["slug"]}">Book a free demo</a></div>'
    return f'<a class="btn btn--primary" href="{{R}}contact/?service={x["slug"]}">Ask for a quote</a>'


def hosting_block(title="Hosted your way"):
    cards = "".join(f'<div class="host-card">{G.icon(ic, 40)}<h3>{e(a)}</h3><p>{e(b)}</p></div>'
                    for (a, b), ic in zip(C.HOSTING, ["cloud", "web", "erp"]))
    return f'''<section class="band band--white"><div class="wrap">
<div class="sec-head"><h2>{e(title)}</h2><p>You choose where it runs, and you can change your mind later without losing any data.</p></div>
<div class="grid grid--3">{cards}</div></div></section>'''


def build_orchardone():
    O = C.ORCHARDONE
    S = C.SITE
    feats = "".join(f'<div class="feat"><span class="tick" aria-hidden="true"></span><div><h3>{e(a)}</h3><p>{e(t)}</p></div></div>' for a, t in O["features"])
    flyers = "".join(f'<a class="flyer-thumb" href="{{R}}img/brand/{f}"><img src="{{R}}img/brand/{f}" alt="OrchardOne brochure page {i}" width="540" height="960" loading="lazy"></a>'
                     for i, f in enumerate(O["brochure"], 1))
    body = f'''<section class="page-head product-head has-bg" style="background-image:{BG_GRAD},url('{{R}}img/bg/bg-forest-aerial.jpg')"><div class="wrap split" style="align-items:center">
<div>
{crumbs_html([("OrchardOne", "orchardone/")])}
<span class="badge">New: farm management system</span>
<h1>OrchardOne</h1>
<p class="tagline">{e(O["tagline"])}</p>
<p class="lead">{e(O["intro"])}</p>
<div class="btn-row"><a class="btn btn--primary" href="{{R}}contact/?service=orchardone">Book a free demo</a><a class="btn btn--ghost" href="tel:+{S["phone_raw"]}">Call {e(S["phone"])}</a></div>
</div>
{photo("orchardone-hero.jpg", "erp", "oo-hero", "photo photo--std", alt="OrchardOne season overview on a laptop and the field officer app on a phone")}
</div></section>

<section class="band"><div class="wrap split--even split" style="align-items:center">
  {photo("orchardone-field.jpg", "survey", "oo-field", "photo photo--std", alt="OrchardOne field officer app screens: tasks, paclobutrazol application and loan request")}
  <div class="prose"><span class="badge">Field officer app</span><h2>Works with no network</h2>
  <p class="lead">Register farmers, map plots by walking the boundary, and capture pruning, paclobutrazol, flowering and fruit set with photos and GPS. Everything sends itself when the network returns.</p>
  <ul class="checks"><li>Today, this week and overdue tasks for each officer</li><li>Forms that save on the phone with no network</li><li>Photos, time and GPS location on every record</li><li>Loan requests from the field, sent for manager approval</li></ul></div>
</div></section>

<section class="band band--white"><div class="wrap split--even split" style="align-items:center">
  <div class="prose"><span class="badge">Management web portal</span><h2>See your whole season live</h2>
  <p class="lead">Crop calendar progress, plot maps, officer performance and a live feed from the field. Every report exports to Excel.</p>
  <ul class="checks"><li>Season overview with farmers, plots, trees and expected volume</li><li>Crop calendar progress and overdue tasks</li><li>Loan recovery: disbursed, repaid and outstanding</li><li>Officer performance and visit history</li></ul></div>
  {photo("orchardone-portal.jpg", "chart", "oo-portal", "photo photo--std", alt="OrchardOne management portal with season overview and loan recovery screens")}
</div></section>

<section class="band"><div class="wrap">
  <div class="sec-head"><h2>Built for African outgrower schemes</h2><p>Shaped by years of watching how outgrower programmes for mango, pineapple and other crops really run day to day.</p></div>
  <div class="feat-grid">{feats}</div>
</div></section>
{hosting_block("Run OrchardOne where it suits you")}
<section class="band"><div class="wrap">
  <div class="sec-head"><h2>Brochure</h2><p>Share these with your team. Tap a page to see it full size.</p></div>
  <div class="brochure">{flyers}</div>
</div></section>
''' + cta("Book a free demo for your company", "We will show OrchardOne with your crops, your regions and your season, and talk through hosting and pricing.")
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "OrchardOne", "applicationCategory": "BusinessApplication",
          "operatingSystem": "Web, Android", "description": O["intro"], "publisher": {"@type": "Organization", "name": "FieldBridge Analytics"}}
    page("orchardone/", "OrchardOne: outgrower management system", "OrchardOne by FieldBridge Analytics: farmers, plots, field officers, crop calendar and farmer loans in one system, with an offline app for the field.", body, "orchardone", jsonld=ld, crumbs=[("OrchardOne", "orchardone/")])


def build_solutions():
    blocks = []
    for x in C.SOLUTIONS:
        inc = "".join(f"<li>{e(i)}</li>" for i in x["includes"])
        refs = ", ".join(f'<a href="{{R}}work/{pp}/">{e(PRJ[pp]["title"])}</a>' for pp in x["projects"] if pp in PRJ)
        blocks.append(f'''<div class="solution" id="{x["slug"]}">
<div><h2>{e(x["name"])}</h2><p class="lead">{e(x["short"])}</p><p class="for"><strong>Best for:</strong> {e(x["for"])}</p>
<p class="for"><strong>Built from:</strong> {refs}</p></div>
<div><h3 style="font-size:var(--s1)">What is included</h3><ul class="checks">{inc}</ul>{solution_button(x)}</div>
</div>''')
    body = page_head("Solutions", "Systems we have already built and tested, packaged so they are quicker to set up and easier to budget for.", [("Solutions", "solutions/")]) + \
        f'<section class="band"><div class="wrap">{"".join(blocks)}</div></section>' + cta("Need something that is not on this list?", "Most of our work is custom. Tell us the problem and we will propose the simplest system that solves it.")
    page("solutions/", "Solutions", "Ready made data and software solutions: farmer SMS alerts, ERPNext for agribusiness, field reporting automation, nonprofit finance reports, SME websites and MEL data systems.", body, "solutions", crumbs=[("Solutions", "solutions/")])


def build_tools():
    count = {t: sum(1 for p in PROJECTS if t in p["tools"]) for t in C.TOOLS}
    groups = []
    for name, ids in C.TOOL_GROUPS:
        items = "".join(
            (f'<li><a href="{{R}}work/?tool={t}">{e(C.TOOLS[t])}<span>{count[t]} {"project" if count[t]==1 else "projects"}</span></a></li>' if count[t]
             else f'<li><a href="{{R}}services/">{e(C.TOOLS[t])}</a></li>') for t in ids)
        groups.append(f"<div><h3>{e(name)}</h3><ul>{items}</ul></div>")
    body = page_head("Tools and technology", "The tools we use every week. Click one to see where we used it.", [("Tools and technology", "tools/")]) + f'''
<section class="band"><div class="wrap"><div class="toolgroups">{"".join(groups)}</div></div></section>
<section class="band band--white"><div class="wrap split--even split">
<div class="prose"><h2>Data protection</h2><p>Every project follows Ghana's Data Protection Act, 2012 (Act 843). For clients in Europe we also work to GDPR principles.</p>
<ul class="checks"><li>Informed consent recorded for every respondent</li><li>Validation rules, deduplication and schema standardisation</li><li>Personal data kept to what the project needs</li><li>Access controls and encrypted connections on every system we host</li></ul></div>
<div class="prose"><h2>Why open tools</h2><p>Where we can, we build on open source and widely used platforms such as ERPNext, Python, R, QGIS and KoboCollect. You avoid expensive licences, you own your data and any competent developer can maintain the system after us.</p></div>
</div></section>''' + cta()
    page("tools/", "Tools and technology", "Power BI, KoboCollect, SurveyCTO, Python, R, Stata, ERPNext, Google Cloud, QGIS and more: the tools FieldBridge Analytics uses.", body, "tools", crumbs=[("Tools and technology", "tools/")])


def build_demos():
    cards = "".join(
        f'<div class="tile"><div class="cover">{G.cover(d["cover"], "demo-" + d["project"], d["name"])}</div><div class="body"><h3>{e(d["name"])}</h3><p>{e(d["text"])}</p>'
        f'<div class="btn-row" style="margin-top:1rem"><a class="btn btn--primary" href="{e(d["url"])}" rel="noopener">Open</a><a class="btn btn--ghost" href="{{R}}work/{d["project"]}/">Case study</a></div></div></div>'
        for d in C.DEMOS if d["project"] in PRJ)
    body = page_head("Open data and demos", "Dashboards, apps and websites we built that are live right now. Open any of them.", [("Open data and demos", "demos/")]) + \
        f'<section class="band"><div class="wrap"><div class="grid grid--2">{cards}</div></div></section>' + cta()
    page("demos/", "Open data and demos", "Live demos by FieldBridge Analytics: AgriIntel Africa, Ghana Forestry Watch, a crop yield prediction app and an ERPNext server.", body, "demos", crumbs=[("Open data and demos", "demos/")])


def build_about():
    A = C.ABOUT
    p = find_photo("george-kumah.jpg")
    portrait_src = f"img/photos/{p}" if p else "img/fallback/portrait.svg"
    gallery_about = ' &nbsp; <a href="{R}gallery/">Photo gallery</a>' if gallery_files() else ""
    story = "".join(f"<p>{e(x)}</p>" for x in A["story"])
    tl = "".join(f"<li><b>{e(a)}</b>{e(b)}</li>" for a, b in A["timeline"])
    certs = "".join(f"<li>{e(x)}</li>" for x in A["certifications"])
    vals = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in A["values"])
    body = page_head("About FieldBridge", A["intro"], [("About", "about/")]) + f'''
<section class="band"><div class="wrap split">
  <div class="prose">{story}
    <h2>Languages</h2><p>{e(", ".join(A["languages"]))}. When you can ask a farmer a question in their own language, you get a better answer.</p>
    <h2>Where we work</h2><p>{e(", ".join(A["countries"]))}, and remotely for clients anywhere.</p>
  </div>
  <aside>
    <div class="portrait" role="img" aria-label="Portrait of George Kumah" style="background-image:url('{{R}}{portrait_src}')"></div>
    <p style="margin-top:1rem"><strong>George Kumah</strong><br><span class="muted">Founder and lead consultant</span></p>
    <p><a href="{e(C.SITE["linkedin"])}" rel="noopener">LinkedIn</a> &nbsp; <a href="{e(C.SITE["github"])}" rel="noopener">GitHub</a>{gallery_about}</p>
  </aside>
</div></section>
<section class="band band--dark"><div class="wrap"><div class="sec-head"><h2>How we work</h2></div><div class="values">{vals}</div></div></section>
<section class="band"><div class="wrap split--even split">
  <div><h2 style="font-size:var(--s3)">Background</h2><ol class="timeline">{tl}</ol></div>
  <div><h2 style="font-size:var(--s3)">Certifications</h2><ul class="checks">{certs}</ul>
  {photo("training-session.jpg", "survey", "training", "photo photo--std", "Training session", "Training session with a field team")}</div>
</div></section>''' + cta()
    ld = {"@context": "https://schema.org", "@type": "Person", "name": "George Kumah", "jobTitle": "Founder, FieldBridge Analytics",
          "alumniOf": ["University of Cape Coast", "Accra Technical University"], "knowsLanguage": A["languages"],
          "sameAs": [C.SITE["linkedin"], C.SITE["github"]]}
    page("about/", "About", A["intro"], body, "about", jsonld=ld, crumbs=[("About", "about/")])


def build_contact():
    S = C.SITE
    if S.get("form") == "php":
        form_attrs = 'action="{R}contact.php"'
        form_hidden = ""
        hp_name = "website"
    else:
        form_attrs = (f'action="https://formsubmit.co/{e(S["email"])}" '
                      f'data-ajax="https://formsubmit.co/ajax/{e(S["email"])}"')
        form_hidden = ('<input type="hidden" name="_subject" value="New enquiry from the FieldBridge website">'
                       '<input type="hidden" name="_template" value="table">'
                       '<input type="hidden" name="_captcha" value="false">'
                       f'<input type="hidden" name="_next" value="{e(S["url"])}/contact/thanks/">')
        hp_name = "_honey"
    svc_opts = "".join(f'<option value="{e(s["name"])}">{e(s["name"])}</option>' for s in C.SERVICES)
    svc_opts += "".join(f'<option value="{e(x["name"])}">{e(x["name"])}</option>' for x in C.SOLUTIONS)
    body = page_head("Contact", "Tell us what you are working on. You will hear back within one working day, even if we are not the right fit.", [("Contact", "contact/")]) + f'''
<section class="band"><div class="wrap split">
  <form id="contact-form" class="form" {form_attrs} method="post" novalidate>
    {form_hidden}
    <div><label for="c-name">Your name</label><input id="c-name" name="name" autocomplete="name" required></div>
    <div><label for="c-email">Email</label><input id="c-email" name="email" type="email" autocomplete="email" required></div>
    <div><label for="c-org">Organisation <span class="hint">(optional)</span></label><input id="c-org" name="organisation" autocomplete="organization"></div>
    <div><label for="c-country">Country</label><select id="c-country" name="country"><option>Ghana</option><option>Côte d'Ivoire</option><option>Burkina Faso</option><option>Nigeria</option><option>Togo</option><option>Senegal</option><option>Other West African country</option><option>Outside West Africa</option></select></div>
    <div><label for="c-service">What do you need?</label><select id="c-service" name="service"><option value="Not sure yet">Not sure yet</option>{svc_opts}</select></div>
    <div><label for="c-budget">Budget <span class="hint">(optional)</span></label><select id="c-budget" name="budget"><option value="">Prefer not to say</option><option>Under GHS 5,000</option><option>GHS 5,000 to 20,000</option><option>GHS 20,000 to 60,000</option><option>Above GHS 60,000</option><option>Donor or grant funded</option></select></div>
    <div class="full"><label for="c-msg">Tell us about the project</label><textarea id="c-msg" name="message" required placeholder="What are you trying to achieve, who will use it, and is there a deadline?"></textarea></div>
    <div class="full"><label class="consent"><input type="checkbox" name="consent" value="yes" required> <span>I agree that FieldBridge Analytics may store my details to reply to this enquiry, as described in the <a href="{{R}}privacy/">privacy policy</a>.</span></label></div>
    <div class="hp" aria-hidden="true"><label for="c-web">Leave this empty</label><input id="c-web" name="{hp_name}" tabindex="-1" autocomplete="off"></div>
    <input type="hidden" name="ts" id="form-ts" value="">
    <p id="form-status" class="form-status" role="status" tabindex="-1"></p>
    <div class="full"><button class="btn btn--primary" type="submit">Send message</button></div>
  </form>
  <aside class="contact-cards">
    <a href="mailto:{e(S["email"])}"><span>Email</span><b>{e(S["email"])}</b></a>
    <a href="tel:+{S["phone_raw"]}"><span>Phone</span><b>{e(S["phone"])}</b></a>
    <a href="tel:+{S["phone2_raw"]}"><span>Phone 2</span><b>{e(S["phone2"])}</b></a>
    <a href="https://wa.me/{S["phone_raw"]}" rel="noopener"><span>WhatsApp</span><b>Chat with us</b></a>
    <a href="{e(S["linkedin"])}" rel="noopener"><span>LinkedIn</span><b>George Kumah</b></a>
    <div><span>Office</span><b>{e(S["city"])}</b><br><span style="margin-top:.4rem">Monday to Friday, 8:00 to 17:00 GMT</span></div>
  </aside>
</div></section>'''
    page("contact/", "Contact", "Contact FieldBridge Analytics in Accra, Ghana by form, email, phone or WhatsApp.", body, "contact", crumbs=[("Contact", "contact/")])
    thanks = page_head("Message sent", "Thank you. We have your message and will reply within one working day.", [("Contact", "contact/"), ("Message sent", "contact/thanks.html")]) + \
        '<section class="band"><div class="wrap"><a class="btn btn--primary" href="{R}work/">Look at our work while you wait</a></div></section>'
    page("contact/thanks/", "Message sent", "Thank you for contacting FieldBridge Analytics.", thanks)
    # simple redirect file used when JavaScript is off
    with open(os.path.join(DIST, "contact", "thanks.html"), "w", encoding="utf-8") as f:
        f.write('<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=thanks/"><link rel="canonical" href="thanks/"><a href="thanks/">Message sent</a>')


def article_html(text):
    out = []
    for block in text.strip().split("\n\n"):
        block = block.strip()
        if block.startswith("## "):
            out.append(f"<h2>{e(block[3:])}</h2>")
        else:
            out.append(f"<p>{e(block)}</p>")
    return "".join(out)


def nice_date(d):
    y, m, dd = d.split("-")
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    return f"{int(dd)} {months[int(m)-1]} {y}"


def build_insights():
    items = "".join(f'<li><a href="{{R}}insights/{a["slug"]}/"><time datetime="{a["date"]}">{nice_date(a["date"])}</time><div><h2>{e(a["title"])}</h2><p>{e(a["summary"])}</p></div></a></li>' for a in C.ARTICLES)
    body = page_head("Insights", "Notes on surveys, reporting and data systems, written from experience.", [("Insights", "insights/")]) + \
        f'<section class="band"><div class="wrap"><ul class="article-list">{items}</ul></div></section>' + cta()
    page("insights/", "Insights", "Articles on field data quality, reporting automation and data systems in West Africa.", body, "insights", crumbs=[("Insights", "insights/")])
    for a in C.ARTICLES:
        body = page_head(a["title"], a["summary"], [("Insights", "insights/"), (a["title"], f'insights/{a["slug"]}/')],
                         f'<p class="muted" style="margin-top:1rem">By George Kumah, <time datetime="{a["date"]}">{nice_date(a["date"])}</time></p>') + \
            f'<section class="band"><div class="wrap"><article class="prose article">{article_html(a["body"])}</article></div></section>' + cta()
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "datePublished": a["date"],
              "author": {"@type": "Person", "name": "George Kumah"}, "publisher": {"@type": "Organization", "name": "FieldBridge Analytics"}}
        page(f'insights/{a["slug"]}/', a["title"], a["summary"], body, "insights", jsonld=ld, og_type="article",
             crumbs=[("Insights", "insights/"), (a["title"], f'insights/{a["slug"]}/')])


def build_legal():
    S = C.SITE
    privacy = f"""## Who we are

FieldBridge Analytics is a data and software consultancy based in {S["city"]}. In this policy "we" means FieldBridge Analytics. You can contact us about privacy at {S["email"]}.

## What we collect on this website

When you use the contact form we collect your name, email address, organisation, country, the service you are interested in, your budget range if you choose to give it, and your message. Our hosting provider also keeps standard server logs, such as IP address, browser type and the pages requested, for security and to keep the site running.

## Why we use it

We use your details only to reply to your enquiry and, if we work together, to manage the project. We do not sell your data and we do not send marketing emails unless you ask for them.

## Legal basis

We process your data with your consent, which you give when you tick the box on the contact form, and where needed to take steps before entering into a contract with you. This follows Ghana's Data Protection Act, 2012 (Act 843) and, for visitors in the European Union or United Kingdom, the General Data Protection Regulation.

## Where your data is kept

Enquiries arrive by email and may be stored in our ERP system. Our email and hosting providers may store data outside Ghana. We use providers that protect data with encryption and access controls.

## How long we keep it

We keep enquiries that do not lead to a project for up to 24 months, then delete them. Project records are kept for as long as the contract and the law require.

## Your rights

You can ask to see the data we hold about you, correct it, delete it or withdraw your consent at any time. Email {S["email"]}. You can also complain to the Data Protection Commission of Ghana.

## Data we handle for clients

When we collect or process data for a client, for example in a survey, the client decides how that data is used and we follow their instructions, the consent given by respondents and the law.

## Changes

We will post any changes to this policy on this page. Last updated {nice_date(TODAY)}."""
    terms = f"""## Using this website

The content on this website is for general information about our services. We work to keep it accurate, but it is not professional advice for your specific situation.

## Projects and quotes

Every project is governed by a written proposal or contract that sets out the scope, price, timeline and payment terms. Those documents take priority over anything on this website.

## Intellectual property

The text, graphics and code of this website belong to FieldBridge Analytics unless stated otherwise. Names of software products such as Power BI, ERPNext or KoboCollect belong to their owners and are used only to describe the tools we work with.

## Links to other sites

We link to live demos and to other websites. We are not responsible for the content of sites we do not control.

## Liability

To the extent the law allows, we are not liable for any loss caused by relying on general information on this website.

## Law

These terms are governed by the laws of the Republic of Ghana.

## Contact

Questions about these terms: {S["email"]}. Last updated {nice_date(TODAY)}."""
    cookies = f"""## The short version

This website does not use advertising or tracking cookies, and it does not set any cookies of its own when you read pages.

## When a cookie is used

The contact form uses one short lived session cookie to stop spam by limiting how many messages can be sent in an hour. It is deleted when you close your browser and contains no personal information.

## Visitor statistics

If we add visitor statistics in future, we will use a privacy friendly service that does not use cookies or track you across websites, and we will update this page first.

## Third party sites

Our live demos and links to LinkedIn, GitHub and WhatsApp open other websites that have their own cookie policies.

## Contact

Questions: {S["email"]}. Last updated {nice_date(TODAY)}."""
    for slug, title, text, desc in [("privacy", "Privacy policy", privacy, "How FieldBridge Analytics collects and protects personal data under Ghana's Data Protection Act and GDPR."),
                                     ("terms", "Terms of service", terms, "Terms for using the FieldBridge Analytics website."),
                                     ("cookies", "Cookie policy", cookies, "FieldBridge Analytics does not use tracking cookies.")]:
        body = page_head(title, desc, [(title, f"{slug}/")]) + f'<section class="band"><div class="wrap"><article class="prose article">{article_html(text)}</article></div></section>'
        page(f"{slug}/", title, desc, body, crumbs=[(title, f"{slug}/")])


def build_gallery():
    files = gallery_files()
    if not files:
        return
    items = "".join(
        f'<figure class="g-item"><a href="{{R}}img/gallery/{e(fn)}"><img src="{{R}}img/gallery/{e(fn)}" alt="{e(caption_from(fn))}" loading="lazy" decoding="async"></a>'
        f'<figcaption>{e(caption_from(fn))}</figcaption></figure>' for fn in files)
    body = page_head("Gallery", "Photos from fieldwork, training sessions and project sites.", [("Gallery", "gallery/")]) + \
        f'<section class="band"><div class="wrap"><div class="gallery">{items}</div></div></section>' + cta()
    page("gallery/", "Gallery", "Photos of FieldBridge Analytics fieldwork, training and projects in Ghana and West Africa.", body, "gallery", crumbs=[("Gallery", "gallery/")])


def build_404():
    body = '''<section class="band notfound"><div class="wrap">
<h1>This page is not here</h1>
<p class="lead">The link may be old or mistyped. These pages will get you back on track.</p>
<div class="btn-row"><a class="btn btn--primary" href="{R}">Go to the home page</a><a class="btn btn--ghost" href="{R}work/">See our work</a><a class="btn btn--ghost" href="{R}contact/">Contact us</a></div>
</div></section>'''
    page("404/", "Page not found", "This page could not be found.", body)
    # root-level 404 with absolute asset paths, for the server to serve on any URL
    src = open(os.path.join(DIST, "404", "index.html"), encoding="utf-8").read().replace('href="../', f'href="{BASE}').replace('src="../', f'src="{BASE}').replace("url('../", f"url('{BASE}")
    with open(os.path.join(DIST, "404.html"), "w", encoding="utf-8") as f:
        f.write(src.replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"'))
    shutil.rmtree(os.path.join(DIST, "404"))
    PAGES.remove("404/")


def build_meta_files():
    S = C.SITE
    urls = "".join(f'<url><loc>{e(S["url"])}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{"1.0" if p=="" else "0.8" if p.count("/")==1 else "0.6"}</priority></url>'
                   for p in PAGES if not p.startswith("contact/thanks"))
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(os.path.join(DIST, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: {BASE}contact/thanks/\n\nSitemap: {S['url']}/sitemap.xml\n")
    with open(os.path.join(DIST, "site.webmanifest"), "w") as f:
        json.dump({"name": S["name"], "short_name": "FieldBridge", "icons": [
            {"src": "img/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "img/icon-512.png", "sizes": "512x512", "type": "image/png"}],
            "theme_color": "#0b1a12", "background_color": "#0b1a12", "display": "standalone", "start_url": "./"}, f)
    with open(os.path.join(DIST, "img", "favicon.svg"), "w") as f:
        f.write(G.favicon_svg())
    with open(os.path.join(DIST, "img", "og.svg"), "w") as f:
        f.write(G.og_svg())
    os.makedirs(os.path.join(DIST, "img", "fallback"), exist_ok=True)
    with open(os.path.join(DIST, "img", "fallback", "portrait.svg"), "w") as f:
        f.write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500"><rect width="400" height="500" fill="#14352a"/>
{G.aerial_body(G.rng_for("portrait"), 400, 500, cell=110, trees=5)}
<rect width="400" height="500" fill="#08160e" fill-opacity=".55"/>
<circle cx="200" cy="200" r="70" fill="#16301f" stroke="#b7e05a" stroke-opacity=".4"/><path d="M80 470c10-95 60-140 120-140s110 45 120 140z" fill="#16301f" stroke="#b7e05a" stroke-opacity=".4"/>
<text x="200" y="222" text-anchor="middle" font-family="sans-serif" font-size="56" font-weight="700" fill="#b7e05a">GK</text></svg>''')


def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    for sub in ["css", "js", "fonts"]:
        shutil.copytree(os.path.join(STATIC, sub), os.path.join(DIST, sub))
    for sub in ["photos", "projects", "gallery", "bg"]:
        copy_images(sub)
    if C.SITE.get("form") == "php":
        for fn in ["contact.php", ".htaccess"]:
            shutil.copy(os.path.join(STATIC, fn), os.path.join(DIST, fn))
    open(os.path.join(DIST, ".nojekyll"), "w").close()
    with open(os.path.join(DIST, "img", "aerial-hero.svg"), "w", encoding="utf-8") as f:
        f.write(G.aerial_svg("hero-aerial"))
    shutil.copytree(os.path.join(STATIC, "img", "brand"), os.path.join(DIST, "img", "brand"))
    for fn in os.listdir(os.path.join(STATIC, "img")):
        fp = os.path.join(STATIC, "img", fn)
        if os.path.isfile(fp):
            shutil.copy(fp, os.path.join(DIST, "img", fn))
    build_home(); build_orchardone(); build_services(); build_industries(); build_work(); build_solutions()
    build_tools(); build_demos(); build_about(); build_contact(); build_insights(); build_legal(); build_gallery(); build_404()
    build_meta_files()
    print(f"Built {len(PAGES)} pages into {DIST}")


if __name__ == "__main__":
    main()
