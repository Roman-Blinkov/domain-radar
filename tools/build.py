#!/usr/bin/env python3
"""Generates the Domain Radar site (brand v3, "Lilac", docs/BRAND.md): index.html (EN), ru/index.html (RU),
brand/index.html (brand book, not linked from the site and noindex, rendered from docs/BRAND.md), privacy-policy.html (chrome only, body from
tools/policy-body.html, never reworded), 404.html, robots.txt, sitemap.xml, llms.txt.
Run: python3 tools/build.py
Copy source of truth: docs/COPY-v2.md, parsed here, so a copy edit is a rebuild.
Images: tools/standins.py (SVG stand-ins until real renders are placed in assets-src/img/radar/<name>.png).
The app screenshots in img/ are real."""
import pathlib, html, json, datetime, re, sys, hashlib, subprocess

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import standins, brandmd

# ---- CONFIG -----------------------------------------------------------------
PLAY = "https://play.google.com/store/apps/details?id=com.blinkov.domainradar"
STUDIO = "https://blinkov.com/"
CONTACT = "contact@blinkov.com"
BASE = "https://radar.blinkov.com/"
# The app ships light and night themes since brand v3 (COPY-v2 section 7). False would make the copy say "dark interface".
APP_HAS_LIGHT = True
# -----------------------------------------------------------------------------

import argparse, shutil
_ap = argparse.ArgumentParser()
_ap.add_argument("--base", default="/", help="URL prefix for the root-absolute links of 404.html (private preview: /radar/)")
_ap.add_argument("--out", default=None, help="write the site here instead of the repo root (the publishable files are copied there first)")
_ap.add_argument("--play-live", action="store_true", help="the app is public on Google Play: link the buttons (default: show 'Coming to Google Play' as a non-link)")
_args = _ap.parse_args()
PLAY_LIVE = _args.play_live
BASE_PATH = _args.base if _args.base.endswith("/") else _args.base + "/"
REPO = pathlib.Path(__file__).resolve().parent.parent
ROOT = pathlib.Path(_args.out).resolve() if _args.out else REPO
if _args.out:
    ROOT.mkdir(parents=True, exist_ok=True)
    for _n in ("style.css", "fonts", "img"):
        _s = REPO / _n
        shutil.copytree(_s, ROOT / _n, dirs_exist_ok=True) if _s.is_dir() else shutil.copy2(_s, ROOT / _n)
SRC = REPO / "assets-src"
TODAY = datetime.date.today().isoformat()
COPY = (REPO / "docs" / "COPY-v2.md").read_text()

# ---- copy parser ------------------------------------------------------------
def sections(text):
    parts = re.split(r"^## (\d+)\. .*$", text, flags=re.M)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}

def subs(body):
    parts = re.split(r"^### (.*)$", body, flags=re.M)
    return [(parts[i].strip(), parts[i + 1].strip().rstrip("-").strip()) for i in range(1, len(parts), 2)]

def sub(body, name):
    for h, t in subs(body):
        if h.lower() == name.lower():
            return t
    for h, t in subs(body):
        if h.lower().startswith(name.lower()):
            return t
    raise KeyError(name)

def field(text, label):
    m = re.search(r"^\*\*" + re.escape(label) + r"[:.]\*\*[ \t]*(.*?)(?=^\*\*[^*\n]+[:.]\*\*|^### |^---\s*$|\n[ \t]*\n|^\d+\. |\Z)", text, flags=re.M | re.S)
    if not m:
        raise KeyError(label)
    return m.group(1).strip().rstrip("-").strip()

def item(text, label):
    """'- **Label:** value' list lines"""
    m = re.search(r"^- \*\*" + re.escape(label) + r":\*\* (.*)$", text, flags=re.M)
    if not m:
        raise KeyError(label)
    return m.group(1).strip()

def numbered(text):
    out = []
    for l in text.splitlines():
        m = re.match(r"^\d+\. \*\*(.+?)\*\*\s*(.*)$", l)
        if m:
            out.append((m.group(1).strip().rstrip("."), m.group(2).strip()))
    return out

def ctas(text):
    return re.findall(r"`([^`]+)`", text)

def faq_pairs(text):
    return [(m.group(1).strip(), m.group(2).strip()) for m in re.finditer(r"^\*\*([^\n*]+\?)\*\*[ \t]*\n(.+?)(?=\n\s*\n|\Z)", text, flags=re.M | re.S)]

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)

def txt(s):
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", s)).strip()

S = sections(COPY)

def tidy_light(s, code):
    """Until the app ships a light theme, the copy says 'dark interface' (COPY-v2 section 7)."""
    if APP_HAS_LIGHT:
        return s
    if code == "en":
        return s.replace(", light and dark.", ", dark interface.")
    return s.replace(", светлая и тёмная тема.", ", тёмный интерфейс.")

def parse(code):
    T = S[1 if code == "en" else 2]
    d = {"code": code}
    h = sub(T, "Hero")
    d["badge"], d["h1"], d["lead"] = field(h, "Badge"), field(h, "H1"), field(h, "Lead")
    d["cta"] = ctas(field(h, "CTAs"))
    d["chips"] = [c.strip() for c in field(h, "Chips").split("·")]
    d["hero_alt"] = field(h, "Hero image alt")
    p = sub(T, "The problem")
    d["pr"] = (field(p, "Eyebrow"), field(p, "H2"), field(p, "Body"))
    f = sub(T, "Features")
    d["f"] = (field(f, "Eyebrow"), field(f, "H2"), field(f, "Lead"))
    d["feats"] = [(tidy_light(a + ".", code).rstrip("."), b) for a, b in numbered(f)]
    w = sub(T, "How it works")
    d["w"] = (field(w, "Eyebrow"), field(w, "H2"))
    d["steps"] = numbered(w)
    d["tech"] = re.search(r"\*\*Technical note[^\n]*\*\*\s*\n(.+?)(?=\n\s*\n|\Z)", w, flags=re.S).group(1).strip()
    s = sub(T, "Screens")
    d["s"] = (field(s, "Eyebrow"), field(s, "H2"))
    d["caps"] = [c.strip() for c in field(s, "Captions").split("·")]
    d["alts"] = [l[2:].strip() for l in s.split("**Alt texts:**")[1].splitlines() if l.startswith("- ")]
    v = sub(T, "Privacy")
    d["v"] = (field(v, "Eyebrow"), field(v, "H2"), field(v, "Lead"))
    d["facts"] = numbered(v)
    d["policy_link"] = ctas(field(v, "Link"))[0]
    q = sub(T, "FAQ")
    d["q"] = (field(q, "Eyebrow"), field(q, "H2"))
    d["faq"] = faq_pairs(q)
    c = sub(T, "Final CTA")
    d["c"] = (field(c, "H2"), field(c, "Body"), ctas(field(c, "CTA"))[0])
    m = sub(T, "Footer and microcopy")
    for k, lab in (("foot", "Footer line"), ("tm", "Trademark line"), ("copy", "Copyright"), ("skip", "Skip link"), ("disc", "Disclaimer"), ("links", "Links")):
        try:
            d[k] = item(m, lab)
        except KeyError:
            d[k] = item(m, lab + " (small, above the footer)") if k == "disc" else ""
    d["nf"] = re.search(r"\*\*404 H1:\*\* (.*?) \*\*Body:\*\* (.*?) \*\*Button:\*\* (.*)", m).groups()
    ix = sub(T, "Indexer fields, " + code.upper())
    head, _, pol = ix.partition("**Privacy policy page")
    d["title"] = item(head, "Title") if False else re.search(r"- Title: (.*)", head).group(1).strip()
    d["desc"] = re.search(r"- Description: (.*)", head).group(1).strip()
    d["llms"] = re.search(r"- llms\.txt: (.*)", head).group(1).strip()
    if pol:
        d["ptitle"] = re.search(r"- Title: (.*)", pol).group(1).strip()
        d["pdesc"] = re.search(r"- Description: (.*)", pol).group(1).strip()
        d["pllms"] = re.search(r"- llms\.txt: (.*)", pol).group(1).strip()
    return d

D = {c: parse(c) for c in ("en", "ru")}
assert all(len(d["feats"]) == 6 and len(d["steps"]) == 3 and len(d["facts"]) == 3 and len(d["faq"]) == 9 and len(d["alts"]) == 3 and len(d["caps"]) == 3
           for d in D.values()), {c: (len(d["feats"]), len(d["steps"]), len(d["facts"]), len(d["faq"])) for c, d in D.items()}

UI = {
    "en": dict(lang="en", up="", home="./", other="ru/", other_label="Русский", other_lang="ru", pre="en-", locale="en_US", alt_locale="ru_RU",
               nav=[("#features", "Features"), ("#how", "How it works"), ("#privacy", "Privacy"), ("#faq", "FAQ")], play_short="Google Play",
               policy="privacy-policy.html", policy_label="Privacy policy", contact="Contact", legal_label="Legal notice", legal_url="https://blinkov.com/legal/",
               brand="brand/", brand_label="Brand book", menu="Menu", nav_aria="Main", studio_label="Blinkov",
               ogalt="Domain Radar: free Android app that tracks domain expiry dates"),
    "ru": dict(lang="ru", up="../", home="./", other="../", other_label="English", other_lang="en", pre="ru-", locale="ru_RU", alt_locale="en_US",
               nav=[("#features", "Возможности"), ("#how", "Как это работает"), ("#privacy", "Приватность"), ("#faq", "Вопросы")], play_short="Google Play",
               policy="../privacy-policy.html", policy_label="Политика конфиденциальности", dl="../download.html", dl_label="Скачать APK", terms="../terms.html", terms_label="Условия использования", contact="Контакты", legal_label="Правовая информация", legal_url="https://blinkov.com/ru/legal/",
               brand="../brand/", brand_label="Фирменный стиль (EN)", menu="Меню", nav_aria="Основное меню",
               studio_label="Blinkov", ogalt="Domain Radar: бесплатное приложение для Android, следит за сроками доменов"),
}

# ---- images -----------------------------------------------------------------
def size(rel):
    return subprocess.run(["magick", "identify", "-format", "%w %h", str(ROOT / rel)], capture_output=True, text=True).stdout.split()

def pic(up, base, alt, eager=False):
    w, h = size(base + ".jpg")
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    return (f'<picture><source srcset="{up}{base}.webp" type="image/webp">'
            f'<img src="{up}{base}.jpg" width="{w}" height="{h}" alt="{html.escape(alt)}"{load}></picture>')

# ---- chrome -----------------------------------------------------------------
SOON = {"en": "Coming to Google Play", "ru": "Скоро в Google Play"}

def play_btn(cls, label, code):
    """Google Play button (Leaf pill): a link when the app is public, otherwise a disabled 'coming soon' button of the same style."""
    if PLAY_LIVE:
        return f'<a class="btn {cls}" href="{PLAY}">{label}</a>'
    return f'<a class="btn {cls}" role="link" aria-disabled="true">{SOON[code]}</a>'

def head(title, desc, url, up, ui, alternates="", robots=False, ld="", og=True):
    ogt = ""
    if og:
        ogt = f"""<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{BASE}img/og-1200x630.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(ui["ogalt"])}">
<meta property="og:site_name" content="Domain Radar">
<meta property="og:locale" content="{ui["locale"]}">
<meta property="og:locale:alternate" content="{ui["alt_locale"]}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{BASE}img/og-1200x630.png">
<meta name="twitter:image:alt" content="{html.escape(ui["ogalt"])}">
"""
    rb = '<meta name="robots" content="noindex">\n' if robots else f'<link rel="canonical" href="{url}">\n'
    return f"""<!doctype html>
<html lang="{ui["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#FAFAF8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1D1A2B" media="(prefers-color-scheme: dark)">
{ogt}{rb}{alternates}<link rel="icon" href="{up}img/icon.svg" type="image/svg+xml">
<link rel="icon" href="{up}img/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{up}img/icon-192.png">
<link rel="preload" href="{up}fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{up}fonts/geistmono-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}style.css">
{ld}</head>
"""

def header(ui, d, up, home, with_nav=True):
    nav = menu = ""
    lang = f'<a href="{ui["other"]}" hreflang="{ui["other_lang"]}" lang="{ui["other_lang"]}">{ui["other_label"]}</a>'
    if with_nav:
        nav = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in ui["nav"])
        menu = "".join(f'<a href="{h}">{n}</a>' for h, n in ui["nav"])
    nav_html = f'<nav class="nav" aria-label="{ui["nav_aria"]}"><ul>{nav}<li>{lang}</li></ul></nav>' if with_nav else ""
    right = play_btn("sm hide-s", ui["play_short"], d["code"])
    if with_nav:
        right += f'<details class="menu"><summary>{ui["menu"]}</summary><div class="sheet">{menu}{lang}</div></details>'
    return f"""<body>
<a class="skip" href="#main">{html.escape(d["skip"])}</a>
<header class="top">
<div class="wrap bar">
<a class="brand" href="{home}"><img src="{up}img/icon.svg" width="32" height="32" alt="">Domain Radar</a>
{nav_html}
<div class="right">{right}</div>
</div>
</header>
"""

def footer(ui, d, up):
    play_link = f'<a href="{PLAY}">Google Play</a>' if PLAY_LIVE else f'<a role="link" aria-disabled="true">{SOON[d["code"]]}</a>'
    return f"""<footer class="foot">
<div class="wrap">
<div class="cols">
<div><span class="mark"><img src="{up}img/icon.svg" width="28" height="28" alt="">Domain Radar</span><p class="stmt">{html.escape(d["disc"])}</p></div>
<nav aria-label="Domain Radar"><span class="label">Domain Radar</span>
{play_link}<a href="{ui.get("dl", up + "download.html")}">{html.escape(ui.get("dl_label", "Download APK"))}</a><a href="{ui.get("policy", up + "privacy-policy.html")}">{html.escape(ui["policy_label"])}</a><a href="{ui.get("terms", up + "terms.html")}">{html.escape(ui.get("terms_label", "Terms of use"))}</a><a href="{ui["other"]}" hreflang="{ui["other_lang"]}" lang="{ui["other_lang"]}">{ui["other_label"]}</a></nav>
<nav aria-label="Blinkov"><span class="label">Blinkov</span>
<a href="{STUDIO}">{html.escape(re.sub(r"\s*\(.*", "", d["foot"]))}</a><a href="mailto:{CONTACT}">{CONTACT}</a><a href="{ui["legal_url"]}">{html.escape(ui["legal_label"])}</a></nav>
</div>
<p class="small">{html.escape(d["copy"])} {html.escape(d["tm"])}</p>
</div>
</footer>
</body>
</html>
"""

def sechead(label, h2, lead=""):
    s = f'<p class="lead">{inline(lead)}</p>' if lead else ""
    return f'<div class="sec-head"><p class="eyebrow">{html.escape(label)}</p><h2>{html.escape(h2)}</h2>{s}</div>'

# ---- JSON-LD ----------------------------------------------------------------
def ld_block(d, ui, url):
    app = {"@type": "MobileApplication", "@id": url + "#app", "name": "Domain Radar", "url": url, "description": d["desc"],
           "operatingSystem": "Android", "applicationCategory": "UtilitiesApplication", "inLanguage": d["code"],
           **({"downloadUrl": PLAY, "installUrl": PLAY} if PLAY_LIVE else {}), "image": BASE + "img/icon-192.png",
           "screenshot": [f"{BASE}img/{ui['pre']}{k}.jpg" for k in ("tracker", "detail", "lookup")],
           "featureList": [txt(a) for a, _ in d["feats"]],
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock"},
           "author": {"@type": "Person", "@id": STUDIO + "#roman", "name": "Roman Blinkov", "url": STUDIO}}
    faq = {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": d["code"], "mainEntity": [
        {"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in d["faq"]]}
    data = json.dumps({"@context": "https://schema.org", "@graph": [app, faq]}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{data}</script>\n'

# ---- pages ------------------------------------------------------------------
def build(code):
    d, ui = D[code], UI[code]
    up = ui["up"]
    url = BASE + ("ru/" if code == "ru" else "")
    alts = (f'<link rel="alternate" hreflang="en" href="{BASE}">\n<link rel="alternate" hreflang="ru" href="{BASE}ru/">\n'
            f'<link rel="alternate" hreflang="x-default" href="{BASE}">\n')
    shots = [(k, d["caps"][i], d["alts"][i]) for i, k in enumerate(("tracker", "detail", "lookup"))]
    cta = d["cta"]
    ring = standins.tag("radar/hero", up, ROOT, SRC, alt="", cls="ring")
    phone = f'<div class="phone">{pic(up, "img/%s%s" % (ui["pre"], shots[0][0]), d["hero_alt"], eager=True)}</div>'
    herotext = (f'<div class="herotext"><p class="eyebrow"><i class="dot"></i>{html.escape(d["badge"])}</p>'
                f'<h1 id="h1">{html.escape(d["h1"])}</h1><p class="lead">{inline(d["lead"])}</p>'
                f'<div class="ctas">{play_btn("", html.escape(cta[0]), d["code"])}'
                f'<a class="btn ghost" href="#how">{html.escape(cta[1])}</a></div>'
                '<ul class="chips">' + "".join(f'<li class="chip">{html.escape(c)}</li>' for c in d["chips"]) + "</ul></div>")
    out = (f'<section class="hero band" aria-labelledby="h1"><div class="wrap herogrid">{herotext}'
           f'<div class="heroart">{ring}{phone}</div></div></section>\n')

    e, h2, body = d["pr"]
    out += f'<section class="sec"><div class="wrap"><div class="statement"><p class="eyebrow">{html.escape(e)}</p><h2>{html.escape(h2)}</h2><p>{inline(body)}</p></div></div></section>\n'

    e, h2, lead = d["f"]
    cards = "".join(f'<li class="fcard"><i class="ico"></i><h3>{inline(a)}</h3><p>{inline(b)}</p></li>' for a, b in d["feats"])
    out += f'<section class="sec alt" id="features"><div class="wrap">{sechead(e, h2, lead)}<ul class="feat">{cards}</ul></div></section>\n'

    e, h2 = d["w"]
    steps = "".join(f'<li class="step"><span class="n">{i}</span><h3>{inline(a)}</h3><p>{inline(b)}</p></li>' for i, (a, b) in enumerate(d["steps"], 1))
    out += (f'<section class="sec" id="how"><div class="wrap">{sechead(e, h2)}<ol class="steps">{steps}</ol>'
            f'<p class="note">{inline(d["tech"])}</p></div></section>\n')

    e, h2 = d["s"]
    figs = "".join(f'<figure><div class="phone">{pic(up, "img/%s%s" % (ui["pre"], k), a)}</div><figcaption>{html.escape(c)}</figcaption></figure>' for k, c, a in shots)
    out += f'<section class="sec alt" id="screens"><div class="wrap">{sechead(e, h2)}<div class="shotrow">{figs}</div></div></section>\n'

    e, h2, lead = d["v"]
    facts = "".join(f'<li><b>{inline(a)}</b> {inline(b)}</li>' for a, b in d["facts"])
    pimg = standins.tag("radar/privacy", up, ROOT, SRC, alt="", cls="")
    out += (f'<section class="sec" id="privacy"><div class="wrap"><div class="split"><div class="art">{pimg}</div><div>'
            f'<p class="eyebrow">{html.escape(e)}</p><h2 class="h2s">{html.escape(h2)}</h2>'
            f'<div class="prose big sp"><p>{inline(lead)}</p></div><ul class="flist">{facts}</ul>'
            f'<p class="more"><a class="btn ghost" href="{ui["policy"]}">{html.escape(d["policy_link"])}</a></p></div></div></div></section>\n')

    e, h2 = d["q"]
    faq = "".join(f"<details><summary><span>{html.escape(q)}</span><i></i></summary><p>{inline(a)}</p></details>" for q, a in d["faq"])
    out += f'<section class="sec alt" id="faq"><div class="wrap">{sechead(e, h2)}<div class="faq">{faq}</div></div></section>\n'

    ch, cb, cc = d["c"]
    cimg = standins.tag("radar/cta", up, ROOT, SRC, alt="", cls="art-bg")
    out += (f'<section class="sec tight"><div class="wrap"><div class="cta band">{cimg}<div class="ctatext"><h2>{html.escape(ch)}</h2><p>{inline(cb)}</p>'
            f'<div class="ctas">{play_btn("", html.escape(cc), d["code"])}</div></div></div></div></section>\n')

    doc = (head(d["title"], d["desc"], url, up, ui, alternates=alts, ld=ld_block(d, ui, url)) + header(ui, d, up, ui["home"]) +
           f'<main id="main">\n{out}</main>\n' + footer(ui, d, up))
    path = ROOT / ("ru/index.html" if code == "ru" else "index.html")
    path.parent.mkdir(exist_ok=True)
    path.write_text(doc)

def build_policy():
    d, ui = D["en"], UI["en"]
    body = (REPO / "tools" / "policy-body.html").read_text()
    url = BASE + "privacy-policy.html"
    ui2 = dict(ui, other="./", other_label="Domain Radar", other_lang="en")
    doc = (head(d["ptitle"], d["pdesc"], url, "", ui) + header(ui2, d, "", "./", with_nav=False) +
           f'<main id="main">\n<div class="wrap tightwrap"><nav class="chips nav-chips" aria-label="Language"><a class="chip" href="#en" lang="en">English</a><a class="chip" href="#ru" lang="ru">Русский</a></nav><div class="doc">\n{body}</div></div>\n</main>\n' + footer(ui, d, ""))
    (ROOT / "privacy-policy.html").write_text(doc)

def build_terms():
    d, ui = D["en"], UI["en"]
    body = (REPO / "tools" / "terms-body.html").read_text()
    ui2 = dict(ui, other="./", other_label="Domain Radar", other_lang="en")
    doc = (head("Domain Radar Terms of Use", "Terms of use of the Domain Radar app, website and APK download.", BASE + "terms.html", "", ui) + header(ui2, d, "", "./", with_nav=False) +
           f'<main id="main">\n<div class="wrap tightwrap"><nav class="chips nav-chips" aria-label="Language"><a class="chip" href="#en" lang="en">English</a><a class="chip" href="#ru" lang="ru">Русский</a></nav><div class="doc">\n{body}</div></div>\n</main>\n' + footer(ui, d, ""))
    (ROOT / "terms.html").write_text(doc)

def build_download():
    d, ui = D["en"], UI["en"]
    meta = json.loads((REPO / "tools" / "download.json").read_text())
    body = (REPO / "tools" / "download-body.html").read_text().format(href="download/" + meta["file"], **meta)
    url = BASE + "download.html"
    ui2 = dict(ui, other="./", other_label="Domain Radar", other_lang="en")
    doc = (head("Download the Domain Radar APK", "Install Domain Radar for Android from a signed APK file: version, SHA-256 and signing certificate.", url, "", ui) + header(ui2, d, "", "./", with_nav=False) +
           f'<main id="main">\n<div class="wrap tightwrap"><nav class="chips nav-chips" aria-label="Language"><a class="chip" href="#en" lang="en">English</a><a class="chip" href="#ru" lang="ru">Русский</a></nav><div class="doc">\n{body}</div></div>\n</main>\n' + footer(ui, d, ""))
    (ROOT / "download.html").write_text(doc)

def build_404():
    d, ui = D["en"], UI["en"]
    h1, b, btn = d["nf"]
    img = standins.tag("radar/404", BASE_PATH, ROOT, SRC, alt="", cls="")
    body = (f'<section class="pagehead"><div class="wrap"><p class="eyebrow"><i class="dot"></i>404</p><h1>{html.escape(h1)}</h1>'
            f'<p class="lead">{html.escape(b)}</p><p class="ctas"><a class="btn" href="{BASE_PATH}">{html.escape(btn)}</a></p>'
            f'<div class="art">{img}</div></div></section>')
    ui404 = dict(ui, policy=BASE_PATH + "privacy-policy.html", dl=BASE_PATH + "download.html", terms=BASE_PATH + "terms.html", brand=BASE_PATH + "brand/", other=BASE_PATH + "ru/")
    doc = (head("Page not found | Domain Radar", "Page not found.", BASE, BASE_PATH, ui, robots=True, og=False) + header(ui, d, BASE_PATH, BASE_PATH, with_nav=False) +
           f'<main id="main">\n{body}\n</main>\n' + footer(ui404, d, BASE_PATH))
    (ROOT / "404.html").write_text(doc)

def build_brand():
    d, ui = D["en"], UI["en"]
    up = "../"
    md = (REPO / "docs" / "BRAND.md").read_text()
    toc, body = brandmd.render(md, up)
    css = (REPO / "style.css").read_text()
    missing = sorted({h for h in re.findall(r'class="[^"]*\b(?:h|f|b)-([0-9A-F]{6})\b', body)} - set(re.findall(r"\.h-([0-9A-F]{6})\{", css)))
    assert not missing, f"style.css lacks colour classes for {missing}"
    url = BASE + "brand/"
    desc = "Domain Radar brand book, version 3 (Lilac): purpose, colour with measured contrast, typography, the icon, shape, imagery and voice."
    ui2 = dict(ui, other="../", other_label="Domain Radar", other_lang="en", policy="../privacy-policy.html", brand="./")
    doc = (head("Domain Radar brand book", desc, url, up, ui, robots=True) + header(ui2, d, up, "../", with_nav=False) +
           f'<main id="main">\n<div class="wrap tightwrap"><div class="bb">{toc}<article class="bbody">\n{body}\n</article></div></div>\n</main>\n' + footer(ui2, d, up))
    (ROOT / "brand").mkdir(exist_ok=True)
    (ROOT / "brand" / "index.html").write_text(doc)

for c in D:
    build(c)
build_policy()
build_download()
build_terms()
build_404()
build_brand()

# ---- crawlers ---------------------------------------------------------------
AGENTS = ["Googlebot", "Bingbot", "DuckDuckBot", "Applebot", "Applebot-Extended", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User",
          "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai", "PerplexityBot", "Perplexity-User", "CCBot", "Bytespider",
          "Amazonbot", "cohere-ai", "Meta-ExternalAgent", "YouBot", "MistralAI-User"]
(ROOT / "robots.txt").write_text("# Search engines and AI crawlers are welcome. Content may be read, indexed and cited.\n" + "".join(
    f"User-agent: {a}\nAllow: /\n\n" for a in AGENTS) + f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
def _alts():
    return "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{BASE}{u}"/>' for h, u in (("en", ""), ("ru", "ru/"), ("x-default", "")))
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod>{_alts()}</url>\n" for u in ("", "ru/"))
    + f"<url><loc>{BASE}privacy-policy.html</loc><lastmod>{TODAY}</lastmod></url>\n<url><loc>{BASE}download.html</loc><lastmod>{TODAY}</lastmod></url>\n<url><loc>{BASE}terms.html</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>\n")
e, r = D["en"], D["ru"]
(ROOT / "llms.txt").write_text(f"""# Domain Radar

> {e["llms"]} Made by Blinkov ({STUDIO}). Contact: {CONTACT}.

## Product
- [Home page (English)]({BASE}): features, screens, privacy and FAQ
- [Home page (Russian)]({BASE}ru/): {r["llms"]}
{f"- [Google Play]({PLAY}): install the app" + chr(10) if PLAY_LIVE else ""}- [Privacy policy]({BASE}privacy-policy.html): {e["pllms"]}
- [Terms of use]({BASE}terms.html): free as-is licence, no warranty, registry data and reminders not guaranteed
- [Download APK]({BASE}download.html): the same app as a signed APK, with SHA-256 and signing certificate

## FAQ
""" + "".join(f"- {txt(q)} {txt(a)}\n" for q, a in e["faq"]) + f"""
## Optional
- [Blinkov, the studio behind the app]({STUDIO})
""")

# ---- cache busting ----------------------------------------------------------
# style.css is cached by browsers (max-age=86400) under a fixed name, so a redeploy could pair
# new HTML with yesterday's CSS. Every page links it with a content hash instead.
_css_v = hashlib.sha256((ROOT / "style.css").read_bytes()).hexdigest()[:10]
for _p in ROOT.rglob("*.html"):
    if any(part in ("assets-src", "tools", "node_modules", ".firebase", "redirect") for part in _p.relative_to(ROOT).parts):
        continue
    _s = _p.read_text()
    _n = re.sub(r'style\.css(\?v=[0-9a-f]+)?"', f'style.css?v={_css_v}"', _s)
    if _n != _s:
        _p.write_text(_n)
