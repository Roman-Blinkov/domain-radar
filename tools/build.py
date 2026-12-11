#!/usr/bin/env python3
"""Generates index.html (EN) and ru/index.html (RU) from one template so the two stay in sync.
Run: python3 tools/build.py   (needs `magick` only to read image sizes). privacy-policy.html is hand-written: do not generate."""
import pathlib, html, subprocess
import json, datetime, re as _re
TODAY = datetime.date.today().isoformat()
ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAY = "https://play.google.com/store/apps/details?id=com.blinkov.domainradar"
STUDIO = "https://blinkov.com/"
CONTACT = "contact@blinkov.com"

def size(rel):
    return subprocess.run(["magick", "identify", "-format", "%w %h", str(ROOT / rel)], capture_output=True, text=True).stdout.split()

def pic(up, base, alt, eager=False, sizes="(min-width: 60rem) 280px, 70vw"):
    w, h = size(base + ".jpg")
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    return (f'<picture><source srcset="{up}{base}.webp" type="image/webp">'
            f'<img src="{up}{base}.jpg" width="{w}" height="{h}" alt="{html.escape(alt)}"{load}></picture>')

L = {
"en": dict(
  lang="en", up="", home="./", other="ru/", other_label="Русский", other_lang="ru", pre="en-",
  title="Domain Radar: domain expiry tracker and WHOIS lookup",
  desc="Track your domains' expiry dates, get reminders, and look up registrar, dates and name servers of any domain. Free. No accounts, no ads, no analytics. Android.",
  skip="Skip to content", nav_aria="Main",
  nav=[("#features", "Features"), ("#screens", "Screens"), ("#privacy", "Privacy"), ("#faq", "FAQ")],
  play="Get it on Google Play", play_short="Google Play", policy="privacy-policy.html", policy_label="Privacy policy",
  badge="Android &middot; Free &middot; No accounts",
  h1="Never lose a domain to a missed renewal.",
  lead="Domain Radar tracks the expiry dates of your domains and looks up the registrar, dates and name servers of any domain. Your list stays on your phone.",
  how="See how it works",
  chips=["No accounts", "No ads", "No analytics"],
  hero_alt="Domain Radar tracker screen: tracked domains with days left until expiry, most urgent first",
  f_eyebrow="Features", f_h="Everything a renewal needs, nothing else.",
  f_lead="One list, one countdown, one reminder before it is too late.",
  feats=[("Your domains", "Registrar, name servers, payment and expiry dates, and notes in one list, most urgent first."),
         ("Reminders", "Local notifications 60, 30, 14, 7, 3 and 1 day before expiry, and on the day itself."),
         ("WHOIS and name servers", "Look up any domain over RDAP, with automatic WHOIS fallback. Keep a history of lookups."),
         ("Fits every screen", "Phones and tablets, light or dark, English and Russian.")],
  s_eyebrow="How it works", s_h="Three steps, then it watches for you.",
  steps=[("Add a domain", "Type a domain you own. The app reads its registry record and shows the expiry date."),
         ("Watch the countdown", "Days left, registrar and name servers sit in one list, sorted by what expires soonest."),
         ("Get a nudge", "A reminder arrives before the deadline, so renewal is a task and not an emergency.")],
  g_eyebrow="Screens", g_h="Built to be read at a glance.",
  shots=[("tracker", "Tracker", "Domain Radar tracker: four domains with days left, registrar and expiry date"),
         ("detail", "Domain detail", "Domain detail screen: 262 days left, expiry date, registrar and name servers"),
         ("lookup", "Lookup", "Lookup screen: registrar, dates and name servers for blinkov.com from RDAP")],
  shots_region="Domain Radar screenshots",
  p_eyebrow="Privacy", p_h="Private by design.",
  p_lead="A list of the domains you care about says a lot about your business. Domain Radar keeps it on your phone.",
  facts=[("No accounts, ads or analytics", "No crash reporting either. The developer receives nothing from your device."),
         ("One kind of network traffic", "The domain you look up goes to the public registry responsible for it (RDAP over HTTPS, or WHOIS on port 43)."),
         ("Stored on the device only", "Your list and history live in the app's private storage and are excluded from cloud backup.")],
  p_link="Read the full privacy policy",
  q_eyebrow="Honest limits", q_h="Questions, answered plainly.",
  faq=[("Is Domain Radar free?", "Yes. It is free, with no ads and no account to create."),
       ("How accurate are the dates?", "Expiry data comes from public registry records and can be incomplete, delayed or wrong. Confirm important dates with your registrar, and do not rely on the app alone to renew a domain."),
       ("Why do some domains show less data?", "Some registries redact fields or do not offer RDAP. Domain Radar tries RDAP first and falls back to WHOIS for zones without it."),
       ("Do reminders always arrive on time?", "Reminders are created on your device by a once-a-day background check. Phones with aggressive battery savers can delay background work, so keep battery optimization from restricting the app."),
       ("Is my list synced or backed up?", "No. Your list and lookup history stay in the app's private storage and are excluded from cloud backup. Removing a domain, clearing history or uninstalling deletes them.")],
  c_h="Check your domains before the next renewal.", c_lead="Free on Google Play. No account needed.",
  foot_made='Domain Radar is made by <a href="https://blinkov.com/">Blinkov</a>.',
  foot_tm="Google Play and the Google Play logo are trademarks of Google LLC.",
  copyright="&copy; 2026 Roman Blinkov.", contact_label="Contact",
  noscript_free="",
),
"ru": dict(
  lang="ru", up="../", home="./", other="../", other_label="English", other_lang="en", pre="ru-",
  title="Domain Radar: учёт сроков доменов и WHOIS-проверка",
  desc="Следите за сроками доменов, получайте напоминания и смотрите регистратора, даты и серверы имён любого домена. Бесплатно, без аккаунтов и рекламы. Android.",
  skip="К содержанию", nav_aria="Основное меню",
  nav=[("#features", "Возможности"), ("#screens", "Экраны"), ("#privacy", "Приватность"), ("#faq", "Вопросы")],
  play="Скачать в Google Play", play_short="Google Play", policy="../privacy-policy.html", policy_label="Политика",
  badge="Android &middot; Бесплатно &middot; Без аккаунтов",
  h1="Не потеряйте домен из-за пропущенного продления.",
  lead="Domain Radar следит за сроками ваших доменов и показывает регистратора, даты и серверы имён любого домена. Ваш список остаётся на телефоне.",
  how="Как это работает",
  chips=["Без аккаунтов", "Без рекламы", "Без аналитики"],
  hero_alt="Экран трекера Domain Radar: домены с количеством дней до окончания, самые срочные сверху",
  f_eyebrow="Возможности", f_h="Всё нужное для продления, и ничего лишнего.",
  f_lead="Один список, один обратный отсчёт и напоминание, пока не поздно.",
  feats=[("Ваши домены", "Регистратор, серверы имён, даты оплаты и окончания, заметки — одним списком, самые срочные сверху."),
         ("Напоминания", "Локальные уведомления за 60, 30, 14, 7, 3 и 1 день до окончания и в сам день."),
         ("WHOIS и серверы имён", "Проверка любого домена через RDAP с автоматическим переходом на WHOIS. История запросов."),
         ("Для любого экрана", "Телефоны и планшеты, светлая и тёмная тема, русский и английский.")],
  s_eyebrow="Как это работает", s_h="Три шага, дальше приложение следит само.",
  steps=[("Добавьте домен", "Введите домен, которым владеете. Приложение прочитает запись реестра и покажет дату окончания."),
         ("Смотрите обратный отсчёт", "Дни до окончания, регистратор и серверы имён собраны в один список, ближайшие сроки сверху."),
         ("Получите напоминание", "Уведомление придёт заранее, и продление останется обычной задачей, а не авралом.")],
  g_eyebrow="Экраны", g_h="Читается с первого взгляда.",
  shots=[("tracker", "Трекер", "Трекер Domain Radar: домены с количеством дней до окончания"),
         ("detail", "Карточка домена", "Карточка домена: дни до окончания, регистратор и серверы имён"),
         ("lookup", "Проверка", "Экран проверки: регистратор, даты и серверы имён из RDAP")],
  shots_region="Скриншоты Domain Radar",
  p_eyebrow="Приватность", p_h="Приватность по умолчанию.",
  p_lead="Список доменов, за которыми вы следите, многое говорит о вашем деле. Domain Radar хранит его на вашем телефоне.",
  facts=[("Ни аккаунтов, ни рекламы, ни аналитики", "И отчётов о сбоях тоже нет. Разработчик ничего не получает с вашего устройства."),
         ("Один вид сетевого трафика", "Домен, который вы проверяете, уходит публичному реестру, отвечающему за него (RDAP по HTTPS или WHOIS, порт 43)."),
         ("Только на устройстве", "Список и история хранятся в закрытом хранилище приложения и не попадают в облачные копии.")],
  p_link="Полная политика конфиденциальности",
  q_eyebrow="Честно об ограничениях", q_h="Вопросы и прямые ответы.",
  faq=[("Domain Radar бесплатный?", "Да. Приложение бесплатное, без рекламы и без регистрации."),
       ("Насколько точны даты?", "Данные о сроках берутся из публичных записей реестров и могут быть неполными, запоздавшими или неверными. Важные даты сверяйте у регистратора и не полагайтесь только на приложение при продлении домена."),
       ("Почему у некоторых доменов меньше данных?", "Некоторые реестры скрывают часть полей или не поддерживают RDAP. Domain Radar сначала пробует RDAP, а для зон без него переходит на WHOIS."),
       ("Напоминания всегда приходят вовремя?", "Напоминания создаются на устройстве ежедневной фоновой проверкой. Телефоны с агрессивной экономией батареи могут откладывать фоновую работу, поэтому не ограничивайте приложение в настройках батареи."),
       ("Список синхронизируется или копируется в облако?", "Нет. Список и история хранятся в закрытом хранилище приложения и исключены из облачных копий. Удаление домена, очистка истории или удаление приложения стирает их.")],
  c_h="Проверьте домены до следующего продления.", c_lead="Бесплатно в Google Play. Аккаунт не нужен.",
  foot_made='Domain Radar сделан студией <a href="https://blinkov.com/">Blinkov</a>.',
  foot_tm="Google Play и логотип Google Play являются товарными знаками Google LLC.",
  copyright="&copy; 2026 Роман Блинков.", contact_label="Контакты",
),
}

ART = '''<svg class="radar" viewBox="0 0 600 600" aria-hidden="true" focusable="false">
<defs><radialGradient id="sweepfade" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#3df2ff" stop-opacity=".0"/><stop offset="1" stop-color="#3df2ff" stop-opacity=".28"/></radialGradient></defs>
<g class="rr"><circle cx="300" cy="300" r="290"/><circle cx="300" cy="300" r="215"/><circle cx="300" cy="300" r="140"/><circle cx="300" cy="300" r="65"/><path d="M300 10V590M10 300H590"/></g>
<g class="sweep"><path d="M300 300 L300 10 A290 290 0 0 1 505 95 Z" fill="url(#sweepfade)"/><path class="lead" d="M300 300V10"/></g>
<circle class="blip" cx="468" cy="150" r="6"/><circle class="blip-ring" cx="468" cy="150" r="16"/>
</svg>'''

def plain(s):
    return _re.sub(r"\s+", " ", html.unescape(_re.sub(r"<[^>]+>", "", s))).strip()

def ld_block(code, t):
    base = "https://radar.blinkov.com/" + ("ru/" if code == "ru" else "")
    app = {"@type": "MobileApplication", "@id": base + "#app", "name": "Domain Radar", "url": base, "description": t["desc"],
           "operatingSystem": "Android", "applicationCategory": "UtilitiesApplication", "inLanguage": t["lang"],
           "downloadUrl": PLAY, "installUrl": PLAY, "image": "https://radar.blinkov.com/img/icon-192.png",
           "screenshot": [f"https://radar.blinkov.com/img/{t['pre']}{k}.jpg" for k, _, _ in t["shots"]],
           "featureList": [plain(a) for a, _ in t["feats"]],
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock"},
           "author": {"@type": "Person", "@id": STUDIO + "#roman", "name": "Roman Blinkov", "url": STUDIO}}
    faq = {"@type": "FAQPage", "@id": base + "#faq", "inLanguage": t["lang"], "mainEntity": [
        {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in t["faq"]]}
    data = json.dumps({"@context": "https://schema.org", "@graph": [app, faq]}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{data}</script>\n'

def build(code):
    t = L[code]; up = t["up"]
    nav = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in t["nav"])
    feats = "".join(f'<li><span class="n" aria-hidden="true">{i:02d}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(t["feats"], 1))
    steps = "".join(f'<li><span class="n" aria-hidden="true">{i}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(t["steps"], 1))
    chips = "".join(f"<li>{c}</li>" for c in t["chips"])
    shots = "".join(
        f'<figure>{pic(up, "img/%s%s" % (t["pre"], k), alt)}<figcaption>{cap}</figcaption></figure>' for k, cap, alt in t["shots"])
    facts = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in t["facts"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    hero = pic(up, "img/%stracker" % t["pre"], t["hero_alt"], eager=True)
    other_href = t["other"]
    out = f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(t["title"])}</title>
<meta name="description" content="{html.escape(t["desc"])}">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#04050b" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#f6f7fb" media="(prefers-color-scheme: light)">
<meta property="og:title" content="{html.escape(t["title"])}">
<meta property="og:description" content="{html.escape(t["desc"])}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://radar.blinkov.com/img/og-1200x630.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Domain Radar: domain expiry tracker and WHOIS lookup for Android">
<meta property="og:site_name" content="Domain Radar">
<meta property="og:locale" content="{"ru_RU" if code == "ru" else "en_US"}">
<meta property="og:locale:alternate" content="{"en_US" if code == "ru" else "ru_RU"}">
<meta property="og:url" content="https://radar.blinkov.com/{"ru/" if code == "ru" else ""}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(t["title"])}">
<meta name="twitter:description" content="{html.escape(t["desc"])}">
<meta name="twitter:image" content="https://radar.blinkov.com/img/og-1200x630.png">
<meta name="twitter:image:alt" content="Domain Radar: domain expiry tracker and WHOIS lookup for Android">
<link rel="canonical" href="https://radar.blinkov.com/{"ru/" if code == "ru" else ""}">
<link rel="alternate" hreflang="en" href="https://radar.blinkov.com/">
<link rel="alternate" hreflang="ru" href="https://radar.blinkov.com/ru/">
<link rel="alternate" hreflang="x-default" href="https://radar.blinkov.com/">
<link rel="icon" href="{up}img/icon-192.png">
<link rel="preload" href="{up}fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}style.css">
{ld_block(code, t)}</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header class="wrap top">
<a class="brand" href="{t["home"]}"><img src="{up}img/icon-192.webp" width="40" height="40" alt="">Domain Radar</a>
<a class="btn small primary hdr-cta" href="{PLAY}">{t["play_short"]}</a>
<nav class="secnav" aria-label="{t["nav_aria"]}"><ul>{nav}<li><a href="{other_href}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{t["other_label"]}</a></li></ul></nav>
</header>
<main id="main">
<section class="hero" aria-labelledby="h1">
<div class="wrap hero-grid">
<div class="hero-copy">
<p class="badge">{t["badge"]}</p>
<h1 id="h1">{t["h1"]}</h1>
<p class="lead">{t["lead"]}</p>
<div class="cta"><a class="btn primary" href="{PLAY}">{t["play"]}</a><a class="btn" href="#features">{t["how"]}</a></div>
<ul class="chips">{chips}</ul>
</div>
<div class="hero-art">{ART}<div class="phone">{hero}</div></div>
</div>
</section>

<section id="features" aria-labelledby="f-h">
<div class="wrap">
<p class="eyebrow">{t["f_eyebrow"]}</p>
<h2 id="f-h">{t["f_h"]}</h2>
<p class="sub">{t["f_lead"]}</p>
<ul class="cards">{feats}</ul>
</div>
</section>

<section id="how" aria-labelledby="s-h" class="alt">
<div class="wrap">
<p class="eyebrow">{t["s_eyebrow"]}</p>
<h2 id="s-h">{t["s_h"]}</h2>
<ol class="steps">{steps}</ol>
</div>
</section>

<section id="screens" aria-labelledby="g-h">
<div class="wrap">
<p class="eyebrow">{t["g_eyebrow"]}</p>
<h2 id="g-h">{t["g_h"]}</h2>
</div>
<div class="wrap">
<div class="shots" role="region" aria-label="{t["shots_region"]}" tabindex="0">{shots}</div>
</div>
</section>

<section id="privacy" aria-labelledby="p-h" class="alt">
<div class="wrap split">
<div>
<p class="eyebrow">{t["p_eyebrow"]}</p>
<h2 id="p-h">{t["p_h"]}</h2>
<p class="sub">{t["p_lead"]}</p>
<p><a class="btn" href="{t["policy"]}">{t["p_link"]}</a></p>
</div>
<ul class="facts">{facts}</ul>
</div>
</section>

<section id="faq" aria-labelledby="q-h">
<div class="wrap narrow">
<p class="eyebrow">{t["q_eyebrow"]}</p>
<h2 id="q-h">{t["q_h"]}</h2>
<div class="faq">{faq}</div>
</div>
</section>

<section class="final" aria-labelledby="c-h">
<div class="wrap">
<h2 id="c-h">{t["c_h"]}</h2>
<p class="sub">{t["c_lead"]}</p>
<div class="cta center"><a class="btn primary" href="{PLAY}">{t["play"]}</a></div>
</div>
</section>
</main>
<footer>
<div class="wrap">
<ul class="flinks"><li><a href="{t["policy"]}">{t["policy_label"]}</a></li><li><a href="{other_href}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{t["other_label"]}</a></li></ul>
<p>{t["copyright"]} {t["foot_made"]}</p>
<p class="small">{t["foot_tm"]}</p>
</div>
</footer>
</body>
</html>
'''
    path = ROOT / ("ru/index.html" if code == "ru" else "index.html")
    path.parent.mkdir(exist_ok=True)
    path.write_text(out)

for c in L: build(c)

AGENTS = ["Googlebot", "Bingbot", "DuckDuckBot", "Applebot", "Applebot-Extended", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User",
          "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai", "PerplexityBot", "Perplexity-User", "CCBot", "Bytespider",
          "Amazonbot", "cohere-ai", "Meta-ExternalAgent", "YouBot", "MistralAI-User"]
(ROOT / "robots.txt").write_text("# Search engines and AI crawlers are welcome. Content may be read, indexed and cited.\n" + "".join(
    f"User-agent: {a}\nAllow: /\n\n" for a in AGENTS) + "User-agent: *\nAllow: /\n\nSitemap: https://radar.blinkov.com/sitemap.xml\n")
_B = "https://radar.blinkov.com/"
def _alts():
    return "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{_B}{u}"/>' for h, u in (("en", ""), ("ru", "ru/"), ("x-default", "")))
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(f"<url><loc>{_B}{u}</loc><lastmod>{TODAY}</lastmod>{_alts()}</url>\n" for u in ("", "ru/"))
    + f"<url><loc>{_B}privacy-policy.html</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>\n")
_e, _r = L["en"], L["ru"]
(ROOT / "llms.txt").write_text(f"""# Domain Radar

> Domain Radar is a free Android app that tracks when your domains expire, sends reminders, and looks up registrar, dates and name servers from public RDAP and WHOIS records. No accounts, no ads, no analytics. Made by Blinkov ({STUDIO}). Contact: {CONTACT}.

## Product
- [Home page (English)]({_B}): features, screens, privacy and FAQ
- [Home page (Russian)]({_B}ru/): the same in Russian
- [Google Play]({PLAY}): install the app
- [Privacy policy]({_B}privacy-policy.html): English and Russian

## FAQ
""" + "".join(f"- {plain(q)} {plain(a)}\n" for q, a in _e["faq"]) + f"""
## Optional
- [Blinkov, the studio behind the app]({STUDIO})
""")

# ---- cache busting ----------------------------------------------------------
# style.css is cached by browsers (max-age=86400) under a fixed name, so a redeploy could pair
# new HTML with yesterday's CSS. Every page links it with a content hash instead.
import hashlib, re
_css_v = hashlib.sha256((ROOT / "style.css").read_bytes()).hexdigest()[:10]
for _p in ROOT.rglob("*.html"):
    if any(part in ("assets-src", "tools", "node_modules", ".firebase", "redirect") for part in _p.relative_to(ROOT).parts):
        continue
    _s = _p.read_text()
    _n = re.sub(r'style\.css(\?v=[0-9a-f]+)?"', f'style.css?v={_css_v}"', _s)
    if _n != _s:
        _p.write_text(_n)
