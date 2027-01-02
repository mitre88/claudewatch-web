#!/usr/bin/env python3
"""Builds the guides, tips, news and search files for claudemonitor.app.

Run from anywhere:  python3 tools/build.py
Content lives in content/<lang>/*.md and content/<lang>/news/*.md.
index.html and landing-i18n.js are the source of the /es/ and /fr/ landings.
"""
import html
import json
import math
import re
from datetime import date
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape as xml

import mdlite

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://claudemonitor.app"
STORE = "https://apps.apple.com/app/id6760924403"
CHECKED = "Claude Code 2.1.353"
LANDINGS = {"en": "/", "es": "/es/", "fr": "/fr/"}
HUBS = {"en": "/guides/", "es": "/es/guias/"}
NEWS = {"en": "/news/", "es": "/es/noticias/"}
FEEDS = {"en": "/feed.xml", "es": "/es/feed.xml"}
MONTHS_ES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()

T = {
    "en": {
        "copy": "Copy", "copied": "Copied", "skip": "Skip to content", "menu": "Main menu", "store": "Download on the App Store",
        "guides": "Guides", "tips": "Tips", "news": "News", "setup": "Set up on Mac", "other": "Español", "home": "Home",
        "toc": "On this page", "updated": "Updated", "minutes": "min read", "checked": f"Based on the docs for {CHECKED}",
        "sources": "Sources", "related": "Keep reading", "crumbs": "Breadcrumb", "resources": "Resources",
        "independent": "ClaudeWatch is an independent app and is not affiliated with Anthropic.",
        "privacy": "Privacy policy", "terms": "Terms", "support": "Support", "source": "Source:",
        "trial": "Free download. 5-day trial, then a paid Pro plan.",
        "last_title": "Take Claude Code with you.", "last_body": "Download ClaudeWatch, then pair it with your Mac.",
        "hub_title": "Claude Code Guides, Tips and News | ClaudeWatch",
        "hub_description": "Guides, 20 tips and 15 ready-to-copy prompts for Claude Code on a Mac: alerts, usage limits, CLAUDE.md, permissions and what to do when it gets stuck.",
        "hub_h1": "Guides for the hours you spend with Claude Code.",
        "hub_body": "Prompts to copy, alerts, limits, permissions and what to do when it gets stuck, in plain words. Every guide cites its sources and says when it was last checked.",
        "ask": "Where are you when Claude needs an answer?",
        "options": [
            ("At the Mac, in another window", "waiting", 0), ("Out of the house", "remote", None),
            ("At my desk, with the iPhone beside me", "second-screen", None), ("Anywhere. I just want fewer questions", "permissions", 2)],
        "hub_list": "All the guides", "all_tips": "See all 20 tips", "all_uses": "Read the six cases", "all_news": "See all the news",
        "news_title": "Claude Code and ClaudeWatch News", "news_h1": "What changed, and what to do about it.",
        "news_description": "Dated news about Claude Code, Claude models, iPhone and ClaudeWatch, each with its original source and one practical step.",
        "news_body": "Changes in Claude Code, Claude models, iPhone and ClaudeWatch that affect how you work. Each item links to the original source.",
        "feed": "Subscribe by RSS", "featured_tips": [1, 8, 18],
    },
    "es": {
        "copy": "Copiar", "copied": "Copiado", "skip": "Saltar al contenido", "menu": "Menú principal", "store": "Descargar en App Store",
        "guides": "Guías", "tips": "Trucos", "news": "Noticias", "setup": "Configurar en Mac", "other": "English", "home": "Inicio",
        "toc": "En esta página", "updated": "Actualizado el", "minutes": "min de lectura", "checked": f"Basado en la documentación de {CHECKED}",
        "sources": "Fuentes", "related": "Sigue leyendo", "crumbs": "Ruta de navegación", "resources": "Recursos",
        "independent": "ClaudeWatch es una app independiente y no está afiliada a Anthropic.",
        "privacy": "Política de privacidad", "terms": "Términos", "support": "Soporte", "source": "Fuente:",
        "trial": "Descarga gratuita. Prueba de 5 días y después un plan Pro de pago.",
        "last_title": "Lleva Claude Code contigo.", "last_body": "Descarga ClaudeWatch y luego vincúlalo con tu Mac.",
        "hub_title": "Guías, trucos y noticias de Claude Code | ClaudeWatch",
        "hub_description": "Guías, 20 trucos y 15 mensajes listos para Claude Code en la Mac: alertas, límites de uso, CLAUDE.md, permisos y qué hacer cuando se atora.",
        "hub_h1": "Guías para las horas que pasas con Claude Code.",
        "hub_body": "Mensajes para copiar, alertas, límites, permisos y qué hacer cuando se atora, con palabras sencillas. Cada guía cita sus fuentes y dice cuándo se revisó.",
        "ask": "¿Dónde estás cuando Claude necesita una respuesta?",
        "options": [
            ("En la Mac, en otra ventana", "waiting", 0), ("Fuera de casa", "remote", None),
            ("En mi escritorio, con el iPhone al lado", "second-screen", None), ("Donde sea. Solo quiero que pregunte menos", "permissions", 2)],
        "hub_list": "Todas las guías", "all_tips": "Ver los 20 trucos", "all_uses": "Leer los seis casos", "all_news": "Ver todas las noticias",
        "news_title": "Noticias de Claude Code y ClaudeWatch", "news_h1": "Qué cambió y qué puedes hacer.",
        "news_description": "Noticias con fecha sobre Claude Code, los modelos de Claude, iPhone y ClaudeWatch, cada una con su fuente original y un paso práctico.",
        "news_body": "Cambios en Claude Code, los modelos de Claude, iPhone y ClaudeWatch que afectan tu forma de trabajar. Cada nota enlaza a su fuente original.",
        "feed": "Suscríbete por RSS", "featured_tips": [1, 8, 18],
    },
}

# The content block of the landings. French visitors get their own titles and read the articles in English.
HOME = {
    "en": {"title": "Get more from Claude Code.", "links": ("Guides", "Tips", "Ways to use it", "News"), "today": "Today’s tip", "latest": "Latest news",
           "all_guides": "See all the guides"},
    "es": {"title": "Sácale más a Claude Code.", "links": ("Guías", "Trucos", "Formas de uso", "Noticias"), "today": "El truco de hoy", "latest": "Lo más reciente",
           "all_guides": "Ver todas las guías"},
    "fr": {"title": "Tirez le meilleur de Claude Code.", "links": ("Guides", "Astuces", "Idées d’utilisation", "Actualités"), "today": "L’astuce du jour", "latest": "Dernières actualités",
           "all_guides": "Voir tous les guides", "all_tips": "Voir les 20 astuces", "all_news": "Voir toutes les actualités", "copy": "Copier", "copied": "Copié",
           "note": "Les articles sont en anglais.",
           "pages": {
               "waiting": ("Savoir quand Claude Code vous attend", "Une alerte macOS, une notification push ou un iPhone sur le bureau : lequel choisir, et quand."),
               "limits": ("Les limites d’utilisation de Claude Code : deux horloges", ""),
               "prompts": ("15 prompts pour Claude Code, prêts à copier", ""),
               "claude-md": ("CLAUDE.md : quoi écrire et quoi enlever", ""),
               "stuck": ("Claude Code est bloqué ? Ce que veut dire chaque signe", ""),
               "autonomy": ("Combien de temps laisser un agent travailler seul ?", "")},
           "topics": {"prompts": "Modèles", "claude-md": "Mémoire du projet", "stuck": "Dépannage", "autonomy": "Article", "limits": "Utilisation"}},
}
HOME_LEAD, HOME_LIST = "waiting", ("prompts", "claude-md", "stuck", "autonomy", "limits")
DAILY_TIPS = (1, 5, 8, 11, 12, 14, 18)  # one for each day of the week, all with something to copy


PARTNER_COPY = {
    "es": ["Webs amigas", "Anúnciate aquí", "Publicidad en "],
    "en": ["Partner sites", "Advertise here", "Advertising on "],
    "fr": ["Sites amis", "Annoncez ici", "Publicité sur "],
}


BANNER_COPY = {
    "es": ["Espacio publicitario", "Tu marca aquí", "Muestra tu producto y lleva visitas a tu web."],
    "en": ["Ad space", "Your brand here", "Showcase your product and bring visitors to your site."],
    "fr": ["Espace publicitaire", "Votre marque ici", "Présentez votre produit et attirez des visiteurs sur votre site."],
}


def partner_sites(lang):
    kicker, headline, description = BANNER_COPY[lang]
    title, label, subject = PARTNER_COPY[lang]
    app = 'es' if lang == 'es' else 'en'
    links = [
        ('GTA VI · La Guía Definitiva', 'https://gtavi.page/' + lang, lang),
        ('Veracruz Docente', 'https://veracruzdocente.com/', 'es'),
        ('Robotikum', 'https://robotikum.app/' + lang, lang),
        ('Soma Atlas 3D', 'https://anatomiaen3d.com/' + lang, lang),
        ('Zootomía', 'https://zootomia.com/' + lang, lang),
        ('NextechIA', 'https://nextechia.dev/' + ('' if lang == 'es' else '?lang=' + lang), lang),
        ('DroneSim', 'https://dronesim.app/' + lang, lang),
        ('MiroFish', 'https://mirofish.page/' + ('' if app == 'es' else 'en'), app),
    ]
    items = "\n".join(
        f'<li><a href="{url}" hreflang="{locale}" target="_blank" rel="noopener" translate="no">{name}</a></li>'
        for name, url, locale in links
    )
    mail = 'mailto:bedr10_capacitacion@hotmail.com?subject=' + quote(subject + SITE.removeprefix('https://'))
    return f"""<section class="partner-sites" aria-label="{title}">
<h2>{title}</h2>
<ul>
{items}
</ul>
<a class="partner-invitation" href="{mail}">
  <svg aria-hidden="true" class="ad-window" viewBox="0 0 228 160" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round">
    <g transform="rotate(-7 110 80)">
      <rect x="35" y="31" width="160" height="105" rx="9" fill="currentColor"/>
      <rect x="28" y="24" width="160" height="105" rx="9" fill="white"/>
      <path d="M28 45h160"/>
      <path d="M40 35h.2m7 0h.2m7 0h.2" stroke-width="4"/>
      <path d="M124 35h51" stroke-width="5" opacity=".2"/>
      <rect x="40" y="57" width="58" height="60" rx="4" fill="var(--ad-pop)" stroke="none"/>
      <path d="M69 67v40M49 87h40M55 73l28 28m0-28-28 28" stroke-width="7"/>
      <path d="M111 64h61" stroke-width="6"/>
      <path d="M111 78h52m-52 8h39" opacity=".4" stroke-width="3.5"/>
      <rect x="109" y="97" width="39" height="14" rx="7" fill="currentColor" stroke="none"/>
    </g>
    <path d="m140 91 50 23-23 5-8 22z" fill="currentColor" stroke-width="7"/>
    <path d="m140 91 50 23-23 5-8 22z" fill="var(--ad-pop)"/>
    <path d="m133 85-6-5m15 0v-8m-15 23-8 1" stroke-width="3.5"/>
    <path d="m14 43-7-5m13-6-3-9m14 1 2-9m167 28 8-5m-7 17 12 1m-15 11 8 5" stroke-width="3"/>
  </svg>
  <span class="ad-message">
    <span class="ad-kicker">{kicker}</span>
    <strong class="ad-heading">{headline}</strong>
    <span class="ad-copy">{description}</span>
  </span>
  <span class="ad-cta">{label}<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round">
    <rect x="2" y="4" width="20" height="16" rx="3"/>
    <path d="m3 6 9 7 9-7"/>
  </svg></span>
</a>
</section>"""


def switchable_partners(lang):
    """Only the root, on load, and the help pages can change language without navigating."""
    alternates = "".join(
        f'<template data-partners-lang="{other}">{partner_sites(other)}</template>'
        for other in LANDINGS if other != lang
    )
    return f'<div data-partners="{lang}">{partner_sites(lang)}</div>{alternates}'


def update_partners(page, content):
    page, count = re.subn(r"(?s)<!-- build:partners -->.*?<!-- /build:partners -->",
                          lambda _: f"<!-- build:partners -->\n{content}\n<!-- /build:partners -->", page)
    assert count == 1, "Expected one partner block"
    return page


def esc(text):
    return html.escape(text, quote=True)


def nice_date(iso, lang):
    d = date.fromisoformat(iso)
    return f"{d.day} de {MONTHS_ES[d.month - 1]} de {d.year}" if lang == "es" else f"{d:%B} {d.day}, {d.year}"


def load(lang):
    labels = {"copy": T[lang]["copy"], "copied": T[lang]["copied"]}
    pages, news = {}, []
    for file in sorted((ROOT / "content" / lang).glob("*.md")):
        meta, body = mdlite.front_matter(file.read_text(encoding="utf-8"))
        toc = []
        meta.update(lang=lang, body=body, html=mdlite.render(body, labels, toc), toc=toc)
        meta["minutes"] = max(2, math.ceil(mdlite.words(meta["html"]) / 220))
        pages[meta["key"]] = meta
    for file in (ROOT / "content" / lang / "news").glob("*.md"):
        meta, body = mdlite.front_matter(file.read_text(encoding="utf-8"))
        meta.update(html=mdlite.render(body, labels), order=file.name)
        news.append(meta)
    news.sort(key=lambda n: (n["date"], n["order"]), reverse=True)
    return pages, news


def json_ld(graph):
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + data.replace("</", "<\\/") + "</script>"


ORG = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "ClaudeWatch", "url": f"{SITE}/",
       "logo": {"@type": "ImageObject", "url": f"{SITE}/img/icon-512.png", "width": 512, "height": 512}}


def breadcrumb(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": name, "item": SITE + path} for i, (name, path) in enumerate(trail, 1)]}


def head_tags(title, description, path, lang, image, alternates, kind="website", extra=""):
    locale = {"en": "en_US", "es": "es_MX", "fr": "fr_FR"}
    links = "".join(f'\n  <link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in alternates.items())
    links += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}{alternates["en"]}">'
    feed = FEEDS.get(lang, FEEDS["en"])
    return f"""<link rel="canonical" href="{SITE}{path}">{links}
  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="icon" href="/img/icon-192.png" type="image/png" sizes="192x192">
  <link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
  <link rel="alternate" type="application/rss+xml" title="ClaudeWatch" href="{feed}">
  <meta property="og:type" content="{kind}">
  <meta property="og:site_name" content="ClaudeWatch">
  <meta property="og:locale" content="{locale[lang]}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{SITE}{path}">
  <meta property="og:image" content="{SITE}/img/og/{image}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">{extra}"""


def shell(lang, active, title, description, path, pair, image, main, graph, kind="website", extra=""):
    t, other = T[lang], "es" if lang == "en" else "en"
    nav = [("guides", HUBS[lang]), ("tips", PAGES[lang]["tips"]["path"]), ("news", NEWS[lang]), ("setup", LANDINGS[lang] + "#howto")]
    current = lambda key: ' aria-current="page"' if key == active else ""
    links = "\n        ".join(f'<a href="{href}"{current(key)}>{t[key]}</a>' for key, href in nav)
    alternates = {lang: path, other: pair}
    alternates = {"en": alternates["en"], "es": alternates["es"]}
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="theme-color" content="#131416">
  <meta name="apple-itunes-app" content="app-id=6760924403">
  {head_tags(title, description, path, lang, image, alternates, kind, extra)}
  <link rel="stylesheet" href="/landing.css">
  <link rel="stylesheet" href="/guides.css">
  <link rel="stylesheet" href="/partners.css">
  <script defer src="/_vercel/insights/script.js"></script>
  <script defer src="/_vercel/speed-insights/script.js"></script>
  <script defer src="/guides.js"></script>
  {json_ld(graph)}
</head>
<body>
  <a class="skip-link" href="#main">{t["skip"]}</a>
  <header class="site-header">
    <div class="wrap nav-shell">
      <a class="wordmark" href="{LANDINGS[lang]}" aria-label="ClaudeWatch"><span class="wordmark-icon" aria-hidden="true">[cw]</span> ClaudeWatch</a>
      <nav class="nav-links" aria-label="{t["menu"]}">
        {links}
      </nav>
      <div class="nav-actions">
        <a class="lang-link" href="{pair}" hreflang="{other}" lang="{other}">{t["other"]}</a>
        <a class="nav-store store-link" href="{STORE}"><span>App Store</span><span aria-hidden="true">↗</span></a>
      </div>
    </div>
  </header>
  <main id="main" tabindex="-1">
{main}
  </main>
  <footer class="site-footer">
    <div class="wrap footer-shell">
      <div>
        <a class="wordmark" href="{LANDINGS[lang]}" aria-label="ClaudeWatch"><span class="wordmark-icon" aria-hidden="true">[cw]</span> ClaudeWatch</a>
        <p>{t["independent"]}</p>
      </div>
      <nav aria-label="{t["resources"]}">
        <a href="{HUBS[lang]}">{t["guides"]}</a>
        <a href="{NEWS[lang]}">{t["news"]}</a>
        <a href="/support">{t["support"]}</a>
        <a href="/privacy">{t["privacy"]}</a>
        <a href="/terms">{t["terms"]}</a>
      </nav>
      {partner_sites(lang)}
    </div>
  </footer>
</body>
</html>
"""


def rows(pages, lang, level="h3"):
    items = "\n".join(
        f'        <li><a href="{p["path"]}"><span class="key">{p["topic"]}</span>'
        f'<div><{level}>{mdlite.inline(p["title"])}</{level}><p>{mdlite.inline(p["description"])}</p></div>'
        f'<span class="time">{p["minutes"]} {T[lang]["minutes"].split()[0]}</span></a></li>' for p in pages)
    return f'<ul class="rows">\n{items}\n      </ul>'


def news_rows(news, lang):
    items = "\n".join(
        f'        <li><a href="{NEWS[lang]}#{n["id"]}"><span class="key"><time datetime="{n["date"]}">{nice_date(n["date"], lang)}</time></span>'
        f'<div><h3>{mdlite.inline(n["title"])}</h3></div><span class="time">{n["tag"]}</span></a></li>' for n in news)
    return f'<ul class="rows">\n{items}\n      </ul>'


def last_call(lang):
    t = T[lang]
    return f"""    <section class="last" aria-labelledby="last">
      <div class="wrap">
        <div>
          <h2 id="last">{t["last_title"]}</h2>
          <p>{t["last_body"]}</p>
        </div>
        <div>
          <a class="button button-dark store-link" href="{STORE}"><span>{t["store"]}</span><span class="arrow" aria-hidden="true">↗</span></a>
          <small>{t["trial"]}</small>
        </div>
      </div>
    </section>"""


def article(page, pair):
    lang = page["lang"]
    t, pages = T[lang], PAGES[lang]
    trail = [(t["home"], LANDINGS[lang]), (t["guides"], HUBS[lang]), (page["title"], page["path"])]
    toc = "\n".join(f'            <li><a href="#{i}">{name}</a></li>' for i, name in page["toc"])
    sources = "".join(f"<li>{mdlite.inline(s)}</li>" for s in page["sources"])
    checked = f'<span>{t["checked"]}</span>' if any("code.claude.com" in s for s in page["sources"]) else ""
    related = [pages[k] for k in page["related"]]
    classes = "prose" + (" tips" if page["kind"] == "tips" else "")
    main = f"""    <nav class="wrap crumbs" aria-label="{t["crumbs"]}"><ol><li><a href="{HUBS[lang]}">{t["guides"]}</a></li><li>{page["topic"]}</li></ol></nav>
    <article class="wrap">
      <header class="article-head">
        <h1>{mdlite.inline(page["title"])}</h1>
        <p class="deck">{mdlite.inline(page["deck"])}</p>
        <p class="meta"><span>{t["updated"]} <time datetime="{page["updated"]}">{nice_date(page["updated"], lang)}</time></span><span>{page["minutes"]} {t["minutes"]}</span>{checked}</p>
      </header>
      <div class="article-body">
        <div class="{classes}">
{page["html"]}
          <section class="cta" aria-label="ClaudeWatch">
            <div>
              <h2>{page["cta_title"]}</h2>
              <p>{page["cta_body"]}</p>
              <a class="button button-dark store-link" href="{STORE}"><span>{t["store"]}</span><span class="arrow" aria-hidden="true">↗</span></a>
              <small>{t["trial"]}</small>
            </div>
            <img src="/img/preview-home.webp" width="720" height="1565" loading="lazy" decoding="async" alt="">
          </section>
          <section class="sources" aria-labelledby="sources">
            <h2 id="sources">{t["sources"]}</h2>
            <ul>{sources}</ul>
          </section>
        </div>
        <aside class="toc">
          <nav aria-label="{t["toc"]}">
            <details open>
              <summary>{t["toc"]}</summary>
              <ol>
{toc}
              </ol>
            </details>
          </nav>
        </aside>
      </div>
    </article>
    <section class="related" aria-labelledby="related">
      <div class="wrap">
        <h2 id="related">{t["related"]}</h2>
        {rows(related, lang)}
      </div>
    </section>"""
    image = f'{lang}-{page["key"]}'
    url = SITE + page["path"]
    graph = [{
        "@type": "Article", "@id": url + "#article", "headline": page["title"], "description": page["description"],
        "datePublished": page["date"], "dateModified": page["updated"], "inLanguage": lang, "mainEntityOfPage": url,
        "image": f"{SITE}/img/og/{image}.jpg", "author": {"@id": ORG["@id"]}, "publisher": {"@id": ORG["@id"]},
        "citation": [re.search(r"\((https?://[^)]+)\)", s)[1] for s in page["sources"] if "http" in s],
    }, breadcrumb(trail), ORG]
    active = "tips" if page["kind"] == "tips" else "guides"
    extra = (f'\n  <meta property="article:published_time" content="{page["date"]}">'
             f'\n  <meta property="article:modified_time" content="{page["updated"]}">')
    return shell(lang, active, f'{page["seo_title"]}', page["description"], page["path"], pair["path"], image, main, graph, "article", extra)


def tip_cards(page, numbers):
    blocks = re.split(r"(?m)^### ", page["body"])[1:]
    labels = {"copy": "", "copied": ""}
    out = []
    for block in blocks:
        title, _, body = block.partition("\n")
        number = int(title.split(".")[0])
        if number not in numbers:
            continue
        text = re.sub(r"(?ms)^## .*", "", body)
        code = re.search(r"(?ms)^```[^\n]*\n(.*?)\n```", text)
        first = mdlite.render(text.split("\n\n")[0].strip(), labels)
        sample = f"<pre><code>{html.escape(code[1])}</code></pre>" if code and len(code[1]) < 60 else ""
        out.append(f"<li><h3>{mdlite.inline(title.split('. ', 1)[1])}</h3>{first}{sample}</li>")
    return "".join(out)


def hub(lang):
    t, pages, news = T[lang], PAGES[lang], NEWS_ITEMS[lang]
    guides = sorted((p for p in pages.values() if p["kind"] == "guide"), key=lambda p: int(p["order"]))
    tips, uses = pages["tips"], pages["uses"]

    def option(label, key, heading):
        anchor = "" if heading is None else "#" + pages[key]["toc"][heading][0]
        return f'<li><a href="{pages[key]["path"]}{anchor}"><span></span><span>{label}</span></a></li>'

    use_links = "".join(f'<li><a href="{uses["path"]}#{i}">{re.sub(r"^[0-9]+[.] ", "", name)}</a></li>' for i, name in uses["toc"])
    main = f"""    <section class="wrap hub-head">
      <div>
        <h1>{t["hub_h1"]}</h1>
        <p>{t["hub_body"]}</p>
      </div>
      <div class="stage">
        <nav class="ask" aria-labelledby="ask">
          <div class="terminal-top"><span class="terminal-lights" aria-hidden="true"><i></i><i></i><i></i></span> <span>Claude Code</span></div>
          <h2 id="ask">{t["ask"]}</h2>
          <ol>{"".join(option(*o) for o in t["options"])}</ol>
        </nav>
      </div>
    </section>
    <section class="wrap list-section" aria-labelledby="all-guides">
      <h2 id="all-guides">{t["hub_list"]}</h2>
      {rows(guides, lang)}
    </section>
    <section class="shelf">
      <div class="wrap section">
        <div>
          <h2>{tips["title"]}</h2>
          <ul class="tip-list">{tip_cards(tips, t["featured_tips"])}</ul>
          <a class="text-link" href="{tips["path"]}">{t["all_tips"]}</a>
        </div>
        <div>
          <h2>{uses["title"]}</h2>
          <ul class="use-list">{use_links}</ul>
          <a class="text-link" href="{uses["path"]}">{t["all_uses"]}</a>
        </div>
      </div>
    </section>
    <section class="wrap section" aria-labelledby="latest-news">
      <div class="news-strip">
        <h2 id="latest-news">{t["news"]}</h2>
        {news_rows(news[:4], lang)}
        <a class="text-link" href="{NEWS[lang]}">{t["all_news"]}</a>
      </div>
    </section>
{last_call(lang)}"""
    path, pair = HUBS[lang], HUBS["es" if lang == "en" else "en"]
    listed = guides + [tips, uses]
    graph = [{"@type": "CollectionPage", "@id": SITE + path, "url": SITE + path, "name": t["hub_title"], "description": t["hub_description"],
              "inLanguage": lang, "publisher": {"@id": ORG["@id"]},
              "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i, "name": p["title"], "url": SITE + p["path"]} for i, p in enumerate(listed, 1)]}},
             breadcrumb([(t["home"], LANDINGS[lang]), (t["guides"], path)]), ORG]
    return shell(lang, "guides", t["hub_title"], t["hub_description"], path, pair, f"{lang}-hub", main, graph)


def news_page(lang):
    t, news = T[lang], NEWS_ITEMS[lang]
    items = "\n".join(f"""      <article class="news-item" id="{n["id"]}" aria-labelledby="{n["id"]}-title">
        <p class="news-when"><time datetime="{n["date"]}">{nice_date(n["date"], lang)}</time><span>{n["tag"]}</span></p>
        <div class="prose">
          <h2 class="news-title" id="{n["id"]}-title">{mdlite.inline(n["title"])}</h2>
          {n["html"]}
          <p class="news-source">{t["source"]} {mdlite.inline(n["source"])}</p>
        </div>
      </article>""" for n in news)
    main = f"""    <div class="wrap news-head">
      <header class="article-head">
        <h1>{t["news_h1"]}</h1>
        <p class="deck">{t["news_body"]}</p>
        <p class="meta"><a class="text-link" href="{FEEDS[lang]}">{t["feed"]}</a></p>
      </header>
    </div>
    <div class="wrap news-list">
{items}
    </div>
{last_call(lang)}"""
    path, pair = NEWS[lang], NEWS["es" if lang == "en" else "en"]
    latest = max(n["date"] for n in news)
    graph = [{"@type": "CollectionPage", "@id": SITE + path, "url": SITE + path, "name": t["news_title"], "description": t["news_description"],
              "inLanguage": lang, "dateModified": latest, "publisher": {"@id": ORG["@id"]},
              "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i, "name": n["title"], "url": f'{SITE}{path}#{n["id"]}'} for i, n in enumerate(news, 1)]}},
             breadcrumb([(t["home"], LANDINGS[lang]), (t["news"], path)]), ORG]
    return shell(lang, "news", f'{t["news_title"]}', t["news_description"], path, pair, f"{lang}-news", main, graph)


def daily_tips(lang):
    body = PAGES[lang]["tips"]["body"] if lang in PAGES else (ROOT / "content" / lang / "tips.md").read_text(encoding="utf-8")
    words = T.get(lang, HOME[lang])
    tips = {}
    for block in re.split(r"(?m)^### ", body)[1:]:
        title, _, text = block.partition("\n")
        number, _, title = title.partition(". ")
        text = re.sub(r"(?ms)^## .*", "", text).strip()
        tips[int(number)] = f'<h4>{mdlite.inline(title)}</h4>{mdlite.render(text, {"copy": words["copy"], "copied": words["copied"]})}'
    return [tips[n] for n in DAILY_TIPS]


def content_block(lang):
    """Guides, the tip of the day and the latest news, right below the hero of each landing."""
    h, read = HOME[lang], lang if lang in PAGES else "en"
    pages, t = PAGES[read], {**T[read], **h}
    name = lambda key: h.get("pages", {}).get(key, (pages[key]["title"], ""))[0]
    minutes = lambda key: f'{pages[key]["minutes"]} min'
    lead = pages[HOME_LEAD]
    summary = h.get("pages", {}).get(HOME_LEAD, ("", lead["description"]))[1]
    english = "" if read == lang else ' hreflang="en"'
    paths = (HUBS[read], pages["tips"]["path"], pages["uses"]["path"], NEWS[read])
    links = "".join(f'<a href="{path}"{english}>{label}</a>' for label, path in zip(h["links"], paths))
    listed = "".join(f'<li><a href="{pages[k]["path"]}"{english}><h3>{mdlite.inline(name(k))}</h3><span>{minutes(k)}</span><p>{h.get("topics", {}).get(k, pages[k]["topic"])}</p></a></li>' for k in HOME_LIST)
    tips = "".join(f'<li{"" if i == 0 else " hidden"}>{tip}</li>' for i, tip in enumerate(daily_tips(lang)))
    news = "".join(
        f'<li><a href="{NEWS[read]}#{n["id"]}"{english}><time datetime="{n["date"]}">{nice_date(n["date"], read)}</time>'
        f'<h4{"" if read == lang else " lang=" + chr(34) + "en" + chr(34)}>{mdlite.inline(n["title"])}</h4></a></li>' for n in NEWS_ITEMS[read][:3])
    note = f'<p class="home-note">{h["note"]}</p>' if "note" in h else ""
    return f"""<header class="home-head">
          <h2>{h["title"]}</h2>
          <nav aria-label="{h["title"].rstrip(".")}">{links}</nav>
        </header>{note}
        <div class="home-grid">
          <article class="home-lead">
            <a href="{lead["path"]}"{english}>
              <span class="home-stage"><img src="/img/preview-sessions.webp" width="720" height="1565" loading="lazy" decoding="async" alt=""></span>
              <h3>{mdlite.inline(name(HOME_LEAD))}</h3>
              <p>{mdlite.inline(summary)}</p>
              <span>{minutes(HOME_LEAD)}</span>
            </a>
          </article>
          <div class="home-list">
            <ul>{listed}</ul>
            <a class="text-link" href="{HUBS[read]}"{english}>{t["all_guides"]}</a>
          </div>
          <section class="home-tip">
            <h3>{h["today"]}</h3>
            <ul data-daily>{tips}</ul>
            <a class="text-link" href="{pages["tips"]["path"]}"{english}>{t["all_tips"]}</a>
          </section>
          <section class="home-news">
            <h3>{h["latest"]}</h3>
            <ul>{news}</ul>
            <a class="text-link" href="{NEWS[read]}"{english}>{t["all_news"]}</a>
          </section>
        </div>"""


def home_content(lang):
    """The main address is in English and adapts to the visitor's language on load, so it carries the other two as templates."""
    others = "".join(f'\n      <template data-content-lang="{l}">{content_block(l)}</template>' for l in LANDINGS if l != "en") if lang == "en" else ""
    return f"""<!-- build:content -->
    <section class="home-content" id="guides" aria-label="{HOME[lang]["links"][0]}">
      <div class="wrap" data-content>
        {content_block(lang)}
      </div>{others}
    </section>
    <!-- /build:content -->"""


def landing(lang, source, copy):
    """Returns index.html with fresh search tags and, for es and fr, its texts in place."""
    page, words = source, copy.get(lang, {})
    if words:
        def text(match):
            key = match[2]
            return match[1] + html.escape(words.get(key, html.unescape(match[3])), quote=False) + match[4]

        page = re.sub(r'(<[^<>]*\sdata-copy="(\w+)"[^<>]*>)([^<]*)(</)', text, page)
        for marker, attribute in (("data-alt", "alt"), ("data-label", "aria-label")):
            def swap(match):
                value = words.get(re.search(rf'{marker}="(\w+)"', match[0])[1])
                return re.sub(rf'(\s{attribute}=")[^"]*(")', lambda m: m[1] + esc(value) + m[2], match[0]) if value else match[0]

            page = re.sub(rf"<[^<>]*\s{marker}=\"\w+\"[^<>]*>", swap, page)
        if lang == "es":
            page = re.sub(r'href="[^"]*" data-href-es="([^"]+)"', r'href="\1"', page)
        else:
            page = re.sub(r' data-href-es="[^"]+"', "", page)
        page = page.replace('<html lang="en">', f'<html lang="{lang}" data-locale="{lang}">')
        page = page.replace('aria-label="ClaudeWatch">', 'aria-label="ClaudeWatch">').replace('class="wordmark" href="/"', f'class="wordmark" href="{LANDINGS[lang]}"')
        page = page.replace(' selected', "").replace(f'<option value="{lang}"', f'<option value="{lang}" selected')
        page = re.sub(r"(<title[^>]*>)[^<]*", lambda m: m[1] + esc(words["meta_title"]), page)
        page = re.sub(r'(<meta name="description"[^>]*content=")[^"]*', lambda m: m[1] + esc(words["meta_description"]), page)
    title = html.unescape(re.search(r"<title[^>]*>([^<]*)", page)[1])
    description = html.unescape(re.search(r'<meta name="description"[^>]*content="([^"]*)', page)[1])
    get = lambda key: html.unescape(re.search(rf'data-copy="{key}"[^<>]*>([^<]*)', page)[1])
    video = lambda name, slug: {
        "@type": "VideoObject", "name": get(f"clip_{name}_title"), "description": get(f"clip_{name}_summary"),
        "thumbnailUrl": f"{SITE}/img/{slug}-poster.webp", "contentUrl": f"{SITE}/img/{slug}.mp4", "uploadDate": "2026-11-25T00:00:00Z", "duration": "PT7S"}
    graph = [{
        "@type": "MobileApplication", "@id": f"{SITE}/#app", "name": "ClaudeWatch", "description": description, "url": SITE + LANDINGS[lang],
        "operatingSystem": "iOS 17.0 or later", "applicationCategory": "DeveloperApplication", "installUrl": STORE, "inLanguage": lang,
        "image": f"{SITE}/img/icon-512.png", "screenshot": [f"{SITE}/img/preview-{s}.webp" for s in ("home", "sessions", "remote")],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "description": get("hero_note")}, "publisher": {"@id": ORG["@id"]},
    }, {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "ClaudeWatch", "inLanguage": ["en", "es", "fr"], "publisher": {"@id": ORG["@id"]}},
        video("island", "demo-island"), video("duo", "demo-duo"), ORG]
    page, count = re.subn(r"(?s)<!-- build:content -->.*?<!-- /build:content -->", lambda _: home_content(lang), page)
    assert count == 1, "index.html needs one build:content block"
    page = update_partners(page, switchable_partners(lang) if lang == "en" else partner_sites(lang))
    block = head_tags(title, description, LANDINGS[lang], lang, f"{lang}-home", LANDINGS) + "\n  " + json_ld(graph)
    return re.sub(r"(?s)<!-- build:seo -->.*?<!-- /build:seo -->", lambda _: f"<!-- build:seo -->\n  {block}\n  <!-- /build:seo -->", page)


def write(path, text):
    target = ROOT / path.strip("/") / "index.html" if path.endswith("/") else ROOT / path.strip("/")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def sitemap(groups):
    urls = []
    for alternates, modified in groups:
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{p}"/>' for l, p in alternates.items())
        if len(alternates) > 1:
            links += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{alternates["en"]}"/>'
        changed = f"<lastmod>{modified}</lastmod>" if modified else ""
        urls += [f"<url><loc>{SITE}{p}</loc>{changed}{links}</url>" for p in alternates.values()]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")


def feed(lang):
    t = T[lang]
    stamp = lambda iso: date.fromisoformat(iso).strftime("%a, %d %b %Y 12:00:00 GMT")
    absolute = lambda markup: re.sub(r'href="/', f'href="{SITE}/', re.sub(r"<button.*?</button>", "", markup))
    entries = [(n["date"], n["title"], f'{SITE}{NEWS[lang]}#{n["id"]}', absolute(n["html"])) for n in NEWS_ITEMS[lang]]
    entries += [(p["date"], p["title"], SITE + p["path"], html.escape(p["description"])) for p in PAGES[lang].values()]
    entries.sort(key=lambda e: e[0], reverse=True)
    items = "\n".join(f"<item><title>{xml(title)}</title><link>{xml(link)}</link><guid>{xml(link)}</guid>"
                      f"<pubDate>{stamp(day)}</pubDate><description>{xml(body)}</description></item>" for day, title, link, body in entries)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f'<title>{xml(t["hub_title"])}</title><link>{SITE}{HUBS[lang]}</link><description>{xml(t["hub_description"])}</description>'
            f'<language>{lang}</language><atom:link href="{SITE}{FEEDS[lang]}" rel="self" type="application/rss+xml"/>\n{items}\n</channel></rss>\n')


def llms():
    lines = ["# ClaudeWatch", "", "> Independent iPhone app that follows Claude Code sessions running on your Mac over local Wi-Fi. "
             "Requires iOS 17 or later. Free download with a 5-day trial, then a paid Pro plan. Not affiliated with Anthropic.", "",
             f"- [App Store]({STORE})", f"- [Support]({SITE}/support)", ""]
    for lang, heading in (("en", "Guides in English"), ("es", "Guías en español")):
        lines += [f"## {heading}", ""]
        pages = sorted(PAGES[lang].values(), key=lambda p: int(p["order"]))
        lines += [f'- [{p["title"]}]({SITE}{p["path"]}): {p["description"]}' for p in pages]
        lines += [f'- [{T[lang]["news_title"]}]({SITE}{NEWS[lang]}): {T[lang]["news_description"]}', ""]
    return "\n".join(lines)


DATA = {lang: load(lang) for lang in ("en", "es")}
PAGES = {lang: data[0] for lang, data in DATA.items()}
NEWS_ITEMS = {lang: data[1] for lang, data in DATA.items()}


def main():
    assert PAGES["en"].keys() == PAGES["es"].keys(), "Every page needs both languages"
    assert len(NEWS_ITEMS["en"]) == len(NEWS_ITEMS["es"]), "Every news item needs both languages"
    groups = []
    for key, page in PAGES["en"].items():
        pair = PAGES["es"][key]
        write(page["path"], article(page, pair))
        write(pair["path"], article(pair, page))
        groups.append(({"en": page["path"], "es": pair["path"]}, max(page["updated"], pair["updated"])))
    for lang in ("en", "es"):
        write(HUBS[lang], hub(lang))
        write(NEWS[lang], news_page(lang))
        write(FEEDS[lang], feed(lang))
    newest = max(n["date"] for n in NEWS_ITEMS["en"])
    latest = max([newest] + [g[1] for g in groups])

    source = (ROOT / "index.html").read_text(encoding="utf-8")
    raw = (ROOT / "landing-i18n.js").read_text(encoding="utf-8")
    copy = json.loads(raw[raw.index("{"):raw.rindex("}") + 1])
    for lang, path in LANDINGS.items():
        write("/index.html" if lang == "en" else path, landing(lang, source, copy))

    for name in ("support.html", "privacy.html", "terms.html"):
        file = ROOT / name
        file.write_text(update_partners(file.read_text(encoding="utf-8"), switchable_partners("es")), encoding="utf-8")

    groups = [(LANDINGS, latest), (HUBS, latest), (NEWS, newest)] + sorted(groups, key=lambda g: g[0]["en"])
    groups += [({"en": p}, d) for p, d in (("/support", "2026-12-19"), ("/privacy", ""), ("/terms", ""))]
    write("sitemap.xml", sitemap(groups))
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write("llms.txt", llms())
    print(f"{sum(len(g[0]) for g in groups)} URLs in the sitemap, {len(PAGES['en'])} pages and {len(NEWS_ITEMS['en'])} news items per language")


if __name__ == "__main__":
    main()
