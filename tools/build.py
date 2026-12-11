#!/usr/bin/env python3
"""Generates the Domain Radar site (design v2, "Cross-section"): index.html (EN), ru/index.html (RU),
privacy-policy.html (chrome only, body from tools/policy-body.html, never reworded), 404.html,
robots.txt, sitemap.xml, llms.txt.
Run: python3 tools/build.py
Copy source of truth: docs/COPY-v2.md, parsed here, so a copy edit is a rebuild.
Images: tools/standins.py (SVG stand-ins until real renders are placed in assets-src/img/radar/<name>.png).
The app screenshots in img/ are real."""
import pathlib, html, json, datetime, re, sys, hashlib, subprocess

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import standins

# ---- CONFIG -----------------------------------------------------------------
PLAY = "https://play.google.com/store/apps/details?id=com.blinkov.domainradar"
STUDIO = "https://blinkov.com/"
CONTACT = "contact@blinkov.com"
BASE = "https://radar.blinkov.com/"
# The released app is dark-only until the v2 theme ships (COPY-v2 section 7). Flip when the light theme is public.
APP_HAS_LIGHT = False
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
               policy="privacy-policy.html", policy_label="Privacy policy", contact="Contact", menu="Menu", nav_aria="Main", studio_label="Blinkov",
               ogalt="Domain Radar: free Android app that tracks domain expiry dates"),
    "ru": dict(lang="ru", up="../", home="./", other="../", other_label="English", other_lang="en", pre="ru-", locale="ru_RU", alt_locale="en_US",
               nav=[("#features", "Возможности"), ("#how", "Как это работает"), ("#privacy", "Приватность"), ("#faq", "Вопросы")], play_short="Google Play",
               policy="../privacy-policy.html", policy_label="Политика конфиденциальности", contact="Контакты", menu="Меню", nav_aria="Основное меню",
               studio_label="Blinkov", ogalt="Domain Radar: бесплатное приложение для Android, следит за сроками доменов"),
}

# ---- images -----------------------------------------------------------------
class Figs:
    n = 0

def fig(name, up, ratio, caption, cls="", eager=False, alt="", extra=""):
    Figs.n += 1
    img = standins.tag(name, up, ROOT, SRC, alt=alt, eager=eager)
    return (f'<figure class="stage r{ratio.replace(":", "x")} {cls}">{img}{extra}'
            '<i class="tick a"></i><i class="tick b"></i><i class="tick c"></i><i class="tick d"></i>'
            f'<figcaption><span><b>FIG. {Figs.n:02d}</b> / {html.escape(caption)}</span></figcaption></figure>')

def size(rel):
    return subprocess.run(["magick", "identify", "-format", "%w %h", str(ROOT / rel)], capture_output=True, text=True).stdout.split()

def pic(up, base, alt, eager=False):
    w, h = size(base + ".jpg")
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    return (f'<picture><source srcset="{up}{base}.webp" type="image/webp">'
            f'<img src="{up}{base}.jpg" width="{w}" height="{h}" alt="{html.escape(alt)}"{load}></picture>')

# ---- chrome -----------------------------------------------------------------
GLYPH_IMG = '<img src="{up}img/icon-192.webp" width="28" height="28" alt="">'

def head(title, desc, url, up, ui, alternates="", robots=False, ld="", og=True):
    ogt = ""
    if og:
        ogt = f'''<meta property="og:title" content="{html.escape(title)}">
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
'''
    rb = '<meta name="robots" content="noindex">\n' if robots else f'<link rel="canonical" href="{url}">\n'
    return f'''<!doctype html>
<html lang="{ui["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#0A0B0D" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#F2F3F1" media="(prefers-color-scheme: light)">
{ogt}{rb}{alternates}<link rel="icon" href="{up}img/icon-192.png">
<link rel="preload" href="{up}fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{up}fonts/geistmono-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}style.css">
{ld}</head>
'''

def header(ui, d, up, home, with_nav=True, other=None):
    nav = menu = ""
    if with_nav:
        nav = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in ui["nav"])
        menu = "".join(f'<a href="{h}">{n}</a>' for h, n in ui["nav"])
    lang = f'<a href="{ui["other"]}" hreflang="{ui["other_lang"]}" lang="{ui["other_lang"]}">{ui["other_label"]}</a>'
    nav_html = f'<nav aria-label="{ui["nav_aria"]}"><ul>{nav}<li>{lang}</li></ul></nav>' if with_nav else "<span></span>"
    right = (play_btn("sig hide-s", ui["play_short"], d["code"]) +
             f'<details class="menu"><summary>{ui["menu"]}</summary><div class="sheet">{menu}{lang}</div></details>') if with_nav else (
             play_btn("sig", ui["play_short"], d["code"]))
    return f'''<body class="radar">
<a class="skip" href="#main">{html.escape(d["skip"])}</a>
<div class="sline" aria-hidden="true"></div>
<header>
<div class="nav">
<a class="brand" href="{home}"><span class="glyph">{GLYPH_IMG.format(up=up)}</span>Domain Radar</a>
{nav_html}
<div class="right">{right}</div>
</div>
</header>
'''

def footer(ui, d, up):
    play_link = f'<a href="{PLAY}">Google Play</a>' if PLAY_LIVE else f'<a role="link" aria-disabled="true">{SOON[d["code"]]}</a>'
    return f'''<footer class="foot">
<div class="wrap">
<div class="cols">
<div><span class="label">Domain Radar</span><p class="stmt">{html.escape(d["disc"])}</p></div>
<nav aria-label="Domain Radar"><span class="label">Domain Radar</span>
{play_link}<a href="{ui["policy"]}">{html.escape(ui["policy_label"])}</a><a href="{ui["other"]}" hreflang="{ui["other_lang"]}" lang="{ui["other_lang"]}">{ui["other_label"]}</a></nav>
<nav aria-label="Blinkov"><span class="label">Blinkov</span>
<a class="x" href="{STUDIO}"><i class="dot verm"></i>{html.escape(re.sub(r"\s*\(.*", "", d["foot"]))}</a><a href="mailto:{CONTACT}">{CONTACT}</a></nav>
</div>
<div class="big" aria-hidden="true">Radar</div>
<p class="small">{html.escape(d["copy"])} {html.escape(d["tm"])}</p>
</div>
</footer>
</body>
</html>
'''

def sechead(idx, label, h2, sub_=""):
    s = f'<p class="s">{inline(sub_)}</p>' if sub_ else ""
    return f'<div class="sec-head"><span class="label">{idx:02d} / {html.escape(label)}</span><div><h2>{html.escape(h2)}</h2>{s}</div><span></span></div>'

SOON = {"en": "Coming to Google Play", "ru": "Скоро в Google Play"}

def play_btn(cls, label, code):
    """Google Play pill: a link when the app is public, otherwise a disabled 'coming soon' button of the same style."""
    if PLAY_LIVE:
        return f'<a class="pill {cls}" href="{PLAY}">{label}<i class="dot"></i></a>'
    return f'<a class="pill {cls}" role="link" aria-disabled="true">{SOON[code]}<i class="dot"></i></a>'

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
    Figs.n = 0
    url = BASE + ("ru/" if code == "ru" else "")
    alts = (f'<link rel="alternate" hreflang="en" href="{BASE}">\n<link rel="alternate" hreflang="ru" href="{BASE}ru/">\n'
            f'<link rel="alternate" hreflang="x-default" href="{BASE}">\n')
    shots = [(k, d["caps"][i], d["alts"][i]) for i, k in enumerate(("tracker", "detail", "lookup"))]
    phones = "".join(f'<div class="phone">{pic(up, "img/%s%s" % (ui["pre"], k), a, eager=(i == 0))}</div>'
                     for i, (k, _, a) in enumerate(shots[:2]))
    hero_stage = fig("radar/hero", up, "16:9", "Every domain is a point on a clock", cls="herostage", eager=True, extra=f'<div class="phones">{phones}</div>')
    cta = d["cta"]
    herotext = (f'<div class="herotext"><p class="label eyebrow"><i class="dot live"></i>{html.escape(d["badge"])}</p>'
                f'<h1 id="h1">{html.escape(d["h1"])}</h1><p class="lead">{inline(d["lead"])}</p>'
                f'<div class="ctas">{play_btn("sig", html.escape(cta[0]), d["code"])}'
                f'<a class="pill sec" href="#how">{html.escape(cta[1])}</a></div></div>')
    chips = '<ul class="chips status-chips">' + "".join(f'<li class="chip">{html.escape(c)}</li>' for c in d["chips"]) + "</ul>"
    out = f'<section class="hero rhero" aria-labelledby="h1"><div class="wrap"><div class="herobox">{herotext}{hero_stage}</div>{chips}</div></section>\n'

    e, h2, body = d["pr"]
    out += (f'<section><div class="wrap">{sechead(1, e, h2)}<div class="prose big"><p>{inline(body)}</p></div></div></section>\n')

    e, h2, lead = d["f"]
    cards = "".join(f'<li class="fcard"><span class="label">{i:02d}</span><h3>{inline(a)}</h3><p>{inline(b)}</p></li>' for i, (a, b) in enumerate(d["feats"], 1))
    out += f'<section id="features"><div class="wrap">{sechead(2, e, h2, lead)}<ul class="feat f3">{cards}</ul></div></section>\n'

    e, h2 = d["w"]
    steps = "".join(f'<li class="step"><span class="n">{i:02d}</span><h3>{inline(a)}</h3><p>{inline(b)}</p></li>' for i, (a, b) in enumerate(d["steps"], 1))
    out += (f'<section id="how"><div class="wrap">{sechead(3, e, h2)}<ol class="steps">{steps}</ol>'
            f'<p class="note mono-note">{inline(d["tech"])}</p></div></section>\n')

    e, h2 = d["s"]
    figs = "".join(f'<figure>{pic(up, "img/%s%s" % (ui["pre"], k), a)}<figcaption>{html.escape(c)}</figcaption></figure>' for k, c, a in shots)
    out += f'<section id="screens"><div class="wrap">{sechead(4, e, h2)}<div class="shotrow">{figs}</div></div></section>\n'

    e, h2, lead = d["v"]
    facts = "".join(f'<li><b>{inline(a)}</b> {inline(b)}</li>' for a, b in d["facts"])
    pstage = fig("radar/privacy", up, "4:3", "Sealed on the device")
    out += (f'<section id="privacy"><div class="wrap">{sechead(5, e, h2)}<div class="split">{pstage}<div>'
            f'<div class="prose big"><p>{inline(lead)}</p></div><ul class="flist">{facts}</ul>'
            f'<p class="more-link"><a class="pill sec" href="{ui["policy"]}">{html.escape(d["policy_link"])}</a></p></div></div></div></section>\n')

    e, h2 = d["q"]
    faq = "".join(f"<details><summary><span>{html.escape(q)}</span><i></i></summary><p>{inline(a)}</p></details>" for q, a in d["faq"])
    out += f'<section id="faq"><div class="wrap">{sechead(6, e, h2)}<div class="faq">{faq}</div></div></section>\n'

    ch, cb, cc = d["c"]
    cimg = standins.tag("radar/cta", up, ROOT, SRC, alt="")
    out += (f'<section class="tight"><div class="wrap"><div class="cta">{cimg}<h2>{html.escape(ch)}</h2><p class="sub">{inline(cb)}</p>'
            f'<div class="ctarow">{play_btn("sig", html.escape(cc), d["code"])}</div></div></div></section>\n')

    doc = (head(d["title"], d["desc"], url, up, ui, alternates=alts, ld=ld_block(d, ui, url)) + header(ui, d, up, ui["home"]) +
           f'<main id="main">\n{out}</main>\n' + footer(ui, d, up))
    path = ROOT / ("ru/index.html" if code == "ru" else "index.html")
    path.parent.mkdir(exist_ok=True)
    path.write_text(doc)

def build_policy():
    d, ui = D["en"], UI["en"]
    body = (REPO / "tools" / "policy-body.html").read_text()
    url = BASE + "privacy-policy.html"
    ui2 = dict(ui, nav=[("./", "Domain Radar"), ("#en", "English"), ("#ru", "Русский")], other="./", other_label="Domain Radar", other_lang="en")
    doc = (head(d["ptitle"], d["pdesc"], url, "", ui) + header(ui2, d, "", "./", with_nav=False) +
           f'<main id="main">\n<div class="wrap tight"><nav class="chips" aria-label="Language"><a class="chip" href="#en" lang="en">English</a><a class="chip" href="#ru" lang="ru">Русский</a></nav><div class="prose doc">\n{body}</div></div>\n</main>\n' + footer(ui, d, ""))
    (ROOT / "privacy-policy.html").write_text(doc)

def build_404():
    d, ui = D["en"], UI["en"]
    h1, b, btn = d["nf"]
    img = standins.tag("radar/404", BASE_PATH, ROOT, SRC, alt="")
    body = (f'<section class="pagehead"><div class="wrap"><p class="label eyebrow"><i class="dot live"></i>404</p><h1>{html.escape(h1)}</h1>'
            f'<p class="lead">{html.escape(b)}</p><p class="ctarow"><a class="pill sig" href="{BASE_PATH}">{html.escape(btn)}<i class="dot"></i></a></p>'
            f'<figure class="stage r16x9">{img}<i class="tick a"></i><i class="tick b"></i><i class="tick c"></i><i class="tick d"></i></figure></div></section>')
    doc = (head("Page not found | Domain Radar", "Page not found.", BASE, BASE_PATH, ui, robots=True, og=False) + header(ui, d, BASE_PATH, BASE_PATH, with_nav=False) +
           f'<main id="main">\n{body}\n</main>\n' + footer(ui, d, BASE_PATH))
    (ROOT / "404.html").write_text(doc)

for c in D:
    build(c)
build_policy()
build_404()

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
    + f"<url><loc>{BASE}privacy-policy.html</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>\n")
e, r = D["en"], D["ru"]
(ROOT / "llms.txt").write_text(f"""# Domain Radar

> {e["llms"]} Made by Blinkov ({STUDIO}). Contact: {CONTACT}.

## Product
- [Home page (English)]({BASE}): features, screens, privacy and FAQ
- [Home page (Russian)]({BASE}ru/): {r["llms"]}
{f"- [Google Play]({PLAY}): install the app" + chr(10) if PLAY_LIVE else ""}- [Privacy policy]({BASE}privacy-policy.html): {e["pllms"]}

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
