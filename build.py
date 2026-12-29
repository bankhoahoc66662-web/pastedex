#!/usr/bin/env python3
"""Generates the Pastedex website: static HTML for GitHub Pages.

Where things live:
  content/en.py, vi.py, zh.py      Text of every page and menu, one file per language.
  content/articles/<lang>/...      Help articles, guides, About and Privacy, as HTML.
  assets/                          Stylesheet, script, icons and images.
  contact.txt                      The support email address shown on the site (one line).

Run:  python3 build.py   (then open "Mở trang web Pastedex.command" to preview)

Pages from content/<lang>.py need every language, or the build stops and says
what is missing. An article can be in any of the languages: it is published in
those it has. Images for articles go in assets/articles/ and are written as
<img src="{assets}articles/name.jpg">. To add a language, copy content/en.py and content/articles/en, translate
them, and add the file name to LANGUAGES below.
"""
import email.utils
import hashlib
import html
import importlib.util
import json
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

# The main address of the website (Cloudflare). GitHub Pages serves a copy at
# https://bankhoahoc66662-web.github.io/pastedex/, where the app's update feed lives;
# its pages point search engines here.
SITE = "https://pastedex.com/"
REPO = "https://github.com/bankhoahoc66662-web/pastedex"
DOWNLOAD = REPO + "/releases/latest/download/Pastedex.dmg"
RELEASES = REPO + "/releases"
PRICE_USD = "6.99"
# True while Pastedex is free (the free mode switch on the admin page): pages say so and show the price
# as a plan. Set to False when selling starts. Each language file has a FREE dict with the wording.
FREE_MODE = True
OWNER = "Lâm Dũng"
LANGUAGES = ["en", "vi", "zh"]  # the first one is served at the site root
CONTACT_FILE = "contact.txt"
CONTACT = None  # read from CONTACT_FILE (or $PASTEDEX_SUPPORT_EMAIL) in main()

# Pages built from the language files: key -> path.
PAGES = {
    "home": "",
    "features": "features/",
    "pricing": "pricing/",
    "download": "download/",
    "faq": "faq/",
    "changelog": "changelog/",
    "help": "help/",
    "guides": "guides/",
}
# Old addresses that now forward to a new page.
REDIRECTS = {"privacy.html": "privacy/"}

# --- Small helpers ------------------------------------------------------------

ICONS = {
    "keyboard": '<rect x="2.5" y="6" width="19" height="12" rx="2.5"/><path d="M6.5 10h.01M10 10h.01M13.5 10h.01M17 10h.01M7.5 14h9"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/>',
    "scan": '<path d="M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2M8 10h8M8 14h5"/>',
    "eye": '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
    "pin": '<path d="M9 3h6l-1 6 3 3H7l3-3-1-6zM12 12v9"/>',
    "hash": '<path d="M5 9h14M5 15h14M10 4L8 20M16 4l-2 16"/>',
    "sort": '<path d="M7 4v16M3.5 16.5L7 20l3.5-3.5M17 20V4M13.5 7.5L17 4l3.5 3.5"/>',
    "cards": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="9" cy="10" r="1.8"/><path d="M21 16l-5-5-9 9"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l2.5 2.5M14 9l2 2"/>',
    "filter": '<path d="M4 5h16l-6 7.5V19l-4 1.5v-8L4 5z"/>',
    "pause": '<circle cx="12" cy="12" r="9"/><path d="M10 9v6M14 9v6"/>',
    "paste": '<rect x="6" y="4" width="12" height="17" rx="2.5"/><path d="M9 4h6v3H9zM9 12h6M9 16h4"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.5-4.5L4 8M4 4v4h4M4 13a8 8 0 0 0 14.5 4.5L20 16M20 20v-4h-4"/>',
    "power": '<path d="M12 3v8M7 6.5a7 7 0 1 0 10 0"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 7l8.5 6 8.5-6"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6l8-3z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "tag": '<path d="M3 12V4h8l10 10-8 8L3 12z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
    "chevron": '<path d="M6 9l6 6 6-6"/>',
    "sparkle": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8L19 16z"/>',
    "history": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5M12 7v5l3 2"/>',
    "help": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7M12 17h.01"/>',
}


def icon(name, cls="icon"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def esc(text):
    return html.escape(str(text), quote=True)


def strip_tags(text):
    return html.unescape(re.sub(r"<[^>]+>", "", text))


def slugify(text, fallback):
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug if len(slug) >= 3 else fallback


def fill(text, **values):
    """Replaces {placeholders} in content text; unknown ones are left alone."""
    return re.sub(r"\{(\w+)\}", lambda m: str(values.get(m.group(1), m.group(0))), text)


def load_contact():
    value = os.environ.get("PASTEDEX_SUPPORT_EMAIL", "").strip()
    if not value and os.path.exists(CONTACT_FILE):
        value = open(CONTACT_FILE, encoding="utf-8").read().strip()
    if value and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
        sys.exit(f"{CONTACT_FILE}: '{value}' is not an email address")
    return value or None


# --- Content loading ----------------------------------------------------------

def load_language(name):
    path = os.path.join(HERE, "content", f"{name}.py")
    spec = importlib.util.spec_from_file_location(f"content_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    t = module.T
    if FREE_MODE:
        apply_free_mode(t, module.FREE)
    t["file"] = name
    t["prefix"] = f"{t['dir']}/" if t["dir"] else ""
    return t


def apply_free_mode(t, free):
    """Replaces the wording that differs while Pastedex is free (the FREE dict of the language file)."""
    def merge(target, changes, where):
        for key, value in changes.items():
            if key not in target:
                raise SystemExit(f"FREE.{where}{key} does not exist in the text")
            if isinstance(value, dict):
                merge(target[key], value, f"{where}{key}.")
            else:
                target[key] = value

    merge(t, {k: v for k, v in free.items() if k != "faq"}, "")
    answers = t["pages"]["faq"]["all"]
    for faq_id, (question, answer) in free.get("faq", {}).items():
        positions = [i for i, item in enumerate(answers) if item[0] == faq_id]
        if len(positions) != 1:
            raise SystemExit(f"FREE.faq.{faq_id}: no such question")
        answers[positions[0]] = (faq_id, question, answer)


def compare_keys(base, other, where):
    """Every language must have the same text keys as the first one."""
    problems = []
    if isinstance(base, dict) and isinstance(other, dict):
        for key in base:
            if key not in other:
                problems.append(f"{where}.{key} is missing")
            else:
                problems += compare_keys(base[key], other[key], f"{where}.{key}")
    return problems


META = re.compile(r"\A\s*<!--(.*?)-->", re.S)


def load_articles(lang):
    root = os.path.join(HERE, "content", "articles", lang["file"])
    articles = {}
    for folder, _, files in os.walk(root):
        for name in files:
            if not name.endswith(".html"):
                continue
            path = os.path.join(folder, name)
            key = os.path.relpath(path, root)[:-5].replace(os.sep, "/")
            text = open(path, encoding="utf-8").read()
            match = META.match(text)
            if not match:
                sys.exit(f"{path}: missing the <!-- title: ... --> header")
            meta = {}
            for line in match.group(1).strip().splitlines():
                field, _, value = line.partition(":")
                meta[field.strip()] = value.strip()
            for field in ("title", "description", "updated"):
                if field not in meta:
                    sys.exit(f"{path}: header needs '{field}:'")
            meta["order"] = int(meta.get("order", "99"))
            meta["body"] = text[match.end():].strip()
            meta["key"] = key
            meta["section"] = key.split("/")[0] if "/" in key else None
            articles[key] = meta
    return articles


def load_releases():
    """Versions from the update feed, newest first."""
    ns = {"sparkle": "http://www.andymatuschak.org/xml-namespaces/sparkle"}
    releases = []
    for item in ET.parse(os.path.join(HERE, "appcast.xml")).getroot().iter("item"):
        version = item.findtext("sparkle:shortVersionString", namespaces=ns) or item.findtext("title")
        releases.append({
            "version": version,
            "date": email.utils.parsedate_to_datetime(item.findtext("pubDate")).date(),
            "min_os": item.findtext("sparkle:minimumSystemVersion", namespaces=ns) or "14.0",
            "notes": (item.findtext("description") or "").strip(),
        })
    releases.sort(key=lambda r: [int(p) for p in r["version"].split(".")], reverse=True)
    return releases


# --- Page context -------------------------------------------------------------

def asset_version(name):
    """A short hash of an asset, so browsers fetch it again whenever it changes."""
    with open(os.path.join(HERE, "assets", name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:10]


class Page:
    def __init__(self, site, lang, key, path, section, langs=None):
        self.site, self.lang, self.key, self.path, self.section = site, lang, key, path, section
        self.root = "../" * (lang["prefix"] + path).count("/")
        # The languages this page exists in (an article may not be in all of them).
        self.langs = langs or site["langs"]

    def link(self, path, lang=None):
        """Relative link to a page, so the site works on any host and locally."""
        lang = lang or self.lang
        return (self.root + lang["prefix"] + path) or "./"

    def path_in(self, lang):
        """This page in another language, or its section (or home) page if it has none."""
        return self.path if lang in self.langs else PAGES.get(self.section or "home", "")

    def asset(self, name):
        return f"{self.root}assets/{name}"

    def url(self, path=None, lang=None):
        lang = lang or self.lang
        return SITE + lang["prefix"] + (self.path if path is None else path)

    def date(self, value):
        t = self.lang
        if isinstance(value, str):
            value = date.fromisoformat(value)
        return t["date_format"].format(d=value.day, m=value.month, y=value.year,
                                       month=t["months"][value.month - 1])

    def support_href(self):
        return f"mailto:{CONTACT}" if CONTACT else self.link(PAGES["help"])

    def vars(self):
        latest = self.site["releases"][0]
        contact = (f'<a href="mailto:{CONTACT}">{CONTACT}</a>' if CONTACT
                   else f'<a href="{self.link(PAGES["help"])}">{esc(self.lang["ui"]["nav"]["help"])}</a>')
        values = {"price": PRICE_USD, "version": latest["version"], "owner": OWNER, "contact": contact,
                  "min_os": latest["min_os"].split(".")[0], "dmg": DOWNLOAD, "releases": RELEASES,
                  "assets": self.root + "assets/"}
        # {link_download}, {link_help_auto_paste}, ...: links to every page, usable in any text.
        values.update({f"link_{k}": self.link(path) for k, path in PAGES.items()})
        values.update({f"link_{k.replace('/', '_').replace('-', '_')}": self.link(k + "/")
                       for k in self.site["articles"][self.lang["file"]]})
        return values


# --- Shared parts -------------------------------------------------------------

def head(page, title, description, jsonld, noindex=False):
    t = page.lang
    langs = page.langs
    alternates = "".join(
        f'\n  <link rel="alternate" hreflang="{l["hreflang"]}" href="{page.url(lang=l)}">' for l in langs)
    alternates += f'\n  <link rel="alternate" hreflang="x-default" href="{page.url(lang=langs[0])}">'
    scripts = "".join(
        f'\n  <script type="application/ld+json">{json.dumps(item, ensure_ascii=False)}</script>' for item in jsonld)
    redirect = ""
    if page.key == "home" and page.lang is page.site["langs"][0]:
        # First visit to the English home page: go to the visitor's language.
        rules = " ".join(
            f"if (l.indexOf('{l['hreflang'].split('-')[0]}') === 0) return location.replace('{l['prefix']}');"
            for l in langs[1:])
        redirect = ("\n  <script>(function () { var s; try { s = localStorage.getItem('pdx-lang'); } catch (e) {}"
                    " if (s) return; var l = (navigator.language || '').toLowerCase(); " + rules + " })();</script>")
    robots = '\n  <meta name="robots" content="noindex">' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="{t['html_lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">{robots}
  <link rel="canonical" href="{page.url()}">{alternates}
  <link rel="icon" href="{page.asset('favicon.svg')}" type="image/svg+xml">
  <link rel="icon" href="{page.asset('favicon-32.png')}" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="{page.asset('apple-touch-icon.png')}">
  <meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0b1020" media="(prefers-color-scheme: dark)">
  <meta property="og:type" content="{'website' if page.section is None else 'article'}">
  <meta property="og:site_name" content="Pastedex">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{page.url()}">
  <meta property="og:image" content="{SITE}assets/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="{t['og_locale']}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="{page.asset('style.css')}?v={asset_version('style.css')}">
  <script src="{page.asset('site.js')}?v={asset_version('site.js')}" defer></script>{redirect}{scripts}
</head>"""


def brand(page):
    return (f'<a class="brand" href="{page.link("")}"><img src="{page.asset("icon.svg")}" alt="" width="32" height="32">'
            f'<span>Paste<span class="dex">dex</span></span></a>')


CURRENT = ' aria-current="true"'


def header(page):
    t = page.lang
    ui = t["ui"]
    items = []
    for key in ("features", "pricing", "help", "guides"):
        current = ' aria-current="page"' if page.section == key or page.key == key else ""
        items.append(f'<a href="{page.link(PAGES[key])}"{current}>{esc(ui["nav"][key])}</a>')
    languages = "".join(
        f'<li><a href="{page.link(page.path_in(l), l)}" hreflang="{l["hreflang"]}" lang="{l["html_lang"]}" '
        f'data-lang="{l["file"]}"{CURRENT if l is t else ""}>{esc(l["label"])}</a></li>'
        for l in page.site["langs"])
    return f"""<a class="skip" href="#main">{esc(ui['skip'])}</a>
  <header class="site-header">
    <div class="wrap bar">
      {brand(page)}
      <nav class="nav" id="nav" aria-label="{esc(ui['menu'])}">
        {''.join(items)}
        <a class="btn primary sm nav-cta" href="{page.link(PAGES['download'])}">{icon('download')}{esc(ui['nav']['download'])}</a>
      </nav>
      <details class="lang-menu">
        <summary aria-label="{esc(ui['language'])}">{icon('globe')}<span>{esc(t['short'])}</span>{icon('chevron', 'icon caret')}</summary>
        <ul>{languages}</ul>
      </details>
      <button class="menu-toggle" type="button" aria-controls="nav" aria-expanded="false" aria-label="{esc(ui['menu'])}">{icon('menu', 'icon open')}{icon('close', 'icon shut')}</button>
    </div>
  </header>"""


def footer(page):
    t = page.lang
    ui = t["ui"]
    columns = []
    for title, keys in ui["footer_columns"]:
        links = []
        for key in keys:
            if key == "support":
                href = page.support_href()
            elif key == "releases":
                href = RELEASES
            else:
                href = page.link(PAGES.get(key) or f"{key}/")
            links.append(f'<li><a href="{href}">{esc(ui["footer_links"][key])}</a></li>')
        columns.append(f'<div><h2>{esc(title)}</h2><ul>{"".join(links)}</ul></div>')
    languages = " · ".join(
        f'<a href="{page.link(page.path_in(l), l)}" hreflang="{l["hreflang"]}" lang="{l["html_lang"]}" data-lang="{l["file"]}">{esc(l["label"])}</a>'
        for l in page.site["langs"])
    mail = f'<p><a href="mailto:{CONTACT}">{icon("mail")}{CONTACT}</a></p>' if CONTACT else ""
    return f"""<footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-brand">
          {brand(page)}
          <p>{esc(ui['made_by'])}</p>
          {mail}
        </div>
        {''.join(columns)}
      </div>
      <div class="footer-bottom">
        <span>© {page.site['year']} {OWNER}. {esc(ui['rights'])}</span>
        <span class="footer-langs">{languages}</span>
      </div>
    </div>
  </footer>"""


def layout(page, title, description, main, jsonld=(), noindex=False):
    return f"""{head(page, title, description, list(jsonld), noindex)}
<body>
  {header(page)}
  <main id="main">
{main}
  </main>
  {footer(page)}
</body>
</html>
"""


def breadcrumbs(page, trail):
    """trail: [(label, path or None)]; the home page is added first."""
    ui = page.lang["ui"]
    full = [(ui["home"], "")] + trail
    parts = []
    for i, (label, path) in enumerate(full):
        if i == len(full) - 1:
            parts.append(f'<li aria-current="page">{esc(label)}</li>')
        else:
            parts.append(f'<li><a href="{page.link(path)}">{esc(label)}</a></li>')
    jsonld = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": label,
             "item": page.url(path) if path is not None else page.url()}
            for i, (label, path) in enumerate(full)],
    }
    return f'<nav class="crumbs" aria-label="{esc(ui["breadcrumbs"])}"><ol>{"".join(parts)}</ol></nav>', jsonld


def app_jsonld(page):
    t = page.lang
    latest = page.site["releases"][0]
    author = {"@type": "Person", "name": OWNER}
    if CONTACT:
        author["email"] = CONTACT
    return {
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Pastedex",
        "description": t["pages"]["home"]["description"],
        "url": page.url(""), "image": SITE + "assets/icon.svg", "inLanguage": t["html_lang"],
        "operatingSystem": f"macOS {latest['min_os'].split('.')[0]} or later",
        "applicationCategory": "UtilitiesApplication", "softwareVersion": latest["version"],
        "downloadUrl": DOWNLOAD, "datePublished": latest["date"].isoformat(),
        "offers": {"@type": "Offer", "price": "0" if FREE_MODE else PRICE_USD, "priceCurrency": "USD"},
        "author": author,
    }


def page_head(eyebrow, h1, lead, extra="", narrow=True):
    eyebrow = f'<span class="eyebrow">{esc(eyebrow)}</span>' if eyebrow else ""
    return f"""    <section class="page-hero">
      <div class="wrap{' narrow' if narrow else ''}">
        {eyebrow}
        <h1>{h1}</h1>
        <p class="lead">{lead}</p>{extra}
      </div>
    </section>"""


def feature_cards(items, cls="cards"):
    cards = "".join(
        f'<article class="card feature"><div class="tile tone-{i % 4}">{icon(ic)}</div><h3>{title}</h3><p>{text}</p></article>'
        for i, (ic, title, text) in enumerate(items))
    return f'<div class="{cls}">{cards}</div>'


def faq_list(items, page):
    v = page.vars()
    return "".join(
        f'<details class="qa"><summary>{esc(q)}{icon("chevron", "icon caret")}</summary><div class="answer">{fill(a, **v)}</div></details>'
        for _, q, a in items)


def faq_jsonld(items, page):
    v = page.vars()
    return {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": strip_tags(fill(a, **v))}}
                       for _, q, a in items],
    }


def cta_band(page):
    c = page.lang["ui"]["cta_band"]
    v = page.vars()
    return f"""    <section class="cta-band">
      <div class="wrap">
        <div>
          <h2>{esc(c['title'])}</h2>
          <p>{fill(c['text'], **v)}</p>
        </div>
        <div class="cta">
          <a class="btn light lg" href="{page.link(PAGES['download'])}?start">{icon('download')}{esc(page.lang['ui']['download_trial'])}</a>
          <a class="btn outline-light lg" href="{page.link(PAGES['pricing'])}">{esc(fill(c['price'], **v))}</a>
        </div>
      </div>
    </section>"""


MOCK_COLORS = ["linear-gradient(135deg,#ffd76a,#f5a623)", "linear-gradient(135deg,#5ee1f5,#2f86f0)",
               "linear-gradient(135deg,#ff8fb1,#e0457b)", "linear-gradient(135deg,#7cc3ff,#3d6df2)"]


def mock(t):
    cards = []
    for i, (app, key, when, text, image, pinned) in enumerate(t["mock"]["items"]):
        right = icon("pin", "icon pin") if pinned else ""
        body = '<div class="m-img"></div>' if image else f'<div class="m-text">{esc(text)}</div>'
        key = f'<span class="m-key">{key}</span>' if key else ""
        cards.append(
            f'<div class="m-card{" sel" if i == 0 else ""}"><div class="m-meta"><span class="m-app" style="background:{MOCK_COLORS[i]}"></span>'
            f'<span>{esc(app)}</span>{key}<span class="m-when">{esc(when)}</span>{right}</div>{body}</div>')
    return (f'<div class="mock" aria-hidden="true"><div class="m-bar"><span></span><span></span><span></span></div>'
            f'<div class="m-search">{icon("search")}<span>{esc(t["mock"]["search"])}</span><kbd>⇧⌘C</kbd></div>'
            + "".join(cards) + "</div>")


def steps_list(steps, cls="steps"):
    items = "".join(
        f'<li class="step"><span class="num">{i + 1}</span><h3>{esc(title)}</h3><p>{text}</p></li>'
        for i, (title, text) in enumerate(steps))
    return f'<ol class="{cls}">{items}</ol>'


def checks(items, v, cls="checks col"):
    return f'<ul class="{cls}">' + "".join(f"<li>{icon('check')}<span>{fill(x, **v)}</span></li>" for x in items) + "</ul>"


# --- Pages ---------------------------------------------------------------------

def render_home(page):
    t = page.lang
    p = t["pages"]["home"]
    ui = t["ui"]
    v = page.vars()
    faq_items = [item for item in t["pages"]["faq"]["all"] if item[0] in p["faq_ids"]]
    plan = t["pages"]["pricing"]["plan"]
    main = f"""    <section class="hero">
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <span class="eyebrow">{esc(p['eyebrow'])}</span>
          <h1>{p['h1']}</h1>
          <p class="lead">{p['lead']}</p>
          <div class="cta">
            <a class="btn primary lg" href="{page.link(PAGES['download'])}?start">{icon('download')}{esc(ui['download_trial'])}</a>
            <a class="btn ghost lg" href="{page.link(PAGES['pricing'])}">{esc(fill(p['price_button'], **v))}</a>
          </div>
          {checks(p['meta'], v, 'checks')}
        </div>
        <div class="hero-art">{mock(t)}</div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><h2>{esc(p['features']['title'])}</h2><p>{esc(p['features']['lead'])}</p></div>
        {feature_cards(p['features']['items'])}
        <p class="center more"><a class="link-arrow" href="{page.link(PAGES['features'])}">{esc(p['features']['more'])}{icon('arrow')}</a></p>
      </div>
    </section>

    <section class="section soft">
      <div class="wrap">
        <div class="section-head"><h2>{esc(p['how']['title'])}</h2><p>{esc(p['how']['lead'])}</p></div>
        {steps_list(p['how']['steps'])}
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="privacy-panel">
          <div class="privacy-copy">
            <div class="tile tone-0 big">{icon('shield')}</div>
            <h2>{esc(p['privacy']['title'])}</h2>
            <p>{esc(p['privacy']['text'])}</p>
            <a class="link-arrow light" href="{page.link('privacy/')}">{esc(p['privacy']['more'])}{icon('arrow')}</a>
          </div>
          {checks(p['privacy']['points'], v, 'checks col privacy-points')}
        </div>
      </div>
    </section>

    <section class="section soft">
      <div class="wrap split">
        <div>
          <span class="eyebrow">{esc(ui['nav']['pricing'])}</span>
          <h2 class="h2">{esc(p['pricing']['title'])}</h2>
          <p class="lead small">{fill(p['pricing']['text'], **v)}</p>
          <a class="link-arrow" href="{page.link(PAGES['pricing'])}">{esc(p['pricing']['more'])}{icon('arrow')}</a>
        </div>
        <div class="card plan">
          <div class="price-line{' word' if plan['amount'] else ''}"><span class="amount">{esc(plan['amount'] or '$' + PRICE_USD)}</span><span class="once">{esc(plan['once'])}</span></div>
          {f'<p class="local">{esc(plan["local"])}</p>' if plan['local'] else ''}
          {checks(plan['includes'][:4], v)}
          <a class="btn primary block" href="{page.link(PAGES['download'])}?start">{icon('download')}{esc(ui['download_trial'])}</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap narrow">
        <div class="section-head"><h2>{esc(p['faq_title'])}</h2></div>
        <div class="faq">{faq_list(faq_items, page)}</div>
        <p class="center more"><a class="link-arrow" href="{page.link(PAGES['faq'])}">{esc(p['faq_more'])}{icon('arrow')}</a></p>
      </div>
    </section>

{cta_band(page)}"""
    website = {"@context": "https://schema.org", "@type": "WebSite", "name": "Pastedex",
               "url": page.url(""), "inLanguage": t["html_lang"]}
    return layout(page, p["title"], p["description"], main, [website, app_jsonld(page)])


def render_features(page):
    t = page.lang
    p = t["pages"]["features"]
    crumbs, crumbs_ld = breadcrumbs(page, [(t["ui"]["nav"]["features"], None)])
    ids = [slugify(g["title"], f"group-{i + 1}") for i, g in enumerate(p["groups"])]
    nav = "".join(f'<a href="#{ids[i]}">{esc(g["title"])}</a>' for i, g in enumerate(p["groups"]))
    groups = "\n".join(f"""    <section class="section{' soft' if i % 2 == 0 else ''}" id="{ids[i]}">
      <div class="wrap">
        <div class="section-head left"><h2>{esc(g['title'])}</h2><p>{esc(g['lead'])}</p></div>
        {feature_cards(g['items'], 'cards two')}
      </div>
    </section>""" for i, g in enumerate(p["groups"]))
    main = f"""    <div class="wrap">{crumbs}</div>
{page_head(p['eyebrow'], p['h1'], p['lead'], f'<nav class="chips" aria-label="{esc(p["eyebrow"])}">{nav}</nav>', narrow=False)}
{groups}
{cta_band(page)}"""
    return layout(page, p["title"], p["description"], main, [crumbs_ld, app_jsonld(page)])


def render_pricing(page):
    t = page.lang
    p = t["pages"]["pricing"]
    ui = t["ui"]
    v = page.vars()
    plan = p["plan"]
    crumbs, crumbs_ld = breadcrumbs(page, [(ui["nav"]["pricing"], None)])
    rows = "".join(f'<tr><th scope="row">{esc(r[0])}</th><td>{r[1]}</td><td>{r[2]}</td></tr>' for r in p["compare"]["rows"])
    faq_items = [item for item in t["pages"]["faq"]["all"] if item[0] in p["faq_ids"]]
    local_line = f"""<p class="local">{esc(plan['local'])}</p>""" if plan["local"] else ""
    note_line = f"""<p class="fine">{esc(plan['note'])}</p>""" if plan["note"] else ""
    if p["compare"]["rows"]:
        side = f"""<div class="plan-side">
          <h2 class="h3">{esc(p['compare']['title'])}</h2>
          <div class="table-wrap"><table class="table">
            <thead><tr><th></th><th scope="col">{esc(p['compare']['cols'][0])}</th><th scope="col">{esc(p['compare']['cols'][1])}</th></tr></thead>
            <tbody>{rows}</tbody>
          </table></div>
          <div class="callout">{icon('tag')}<p>{fill(p['callout'], **v)}</p></div>
        </div>"""
    else:
        # Nothing to compare (free mode): the card alone, and the note under it.
        side = f"""<div class="plan-side"><div class="callout">{icon('tag')}<p>{fill(p['callout'], **v)}</p></div></div>"""
    # No "Buy" button while the plan has none (free mode).
    buy_button = f"""<a class="btn primary block" aria-disabled="true" role="link">{esc(plan['buy'])}</a>""" if plan["buy"] else ""
    main = f"""    <div class="wrap">{crumbs}</div>
{page_head(p['eyebrow'], p['h1'], p['lead'], narrow=False)}
    <section class="section tight">
      <div class="wrap pricing-grid">
        <div class="card plan featured">
          <div class="plan-name">Pastedex</div>
          <div class="price-line{' word' if plan['amount'] else ''}"><span class="amount">{esc(plan['amount'] or '$' + PRICE_USD)}</span><span class="once">{esc(plan['once'])}</span></div>
          {local_line}
          {checks(plan['includes'], v)}
          {buy_button}
          <a class="btn {'ghost' if plan['buy'] else 'primary'} block" href="{page.link(PAGES['download'])}?start">{icon('download')}{esc(ui['download_trial'])}</a>
          {note_line}
        </div>
        {side}
      </div>
    </section>
    <section class="section soft">
      <div class="wrap narrow">
        <div class="section-head"><h2>{esc(p['faq_title'])}</h2></div>
        <div class="faq">{faq_list(faq_items, page)}</div>
      </div>
    </section>
{cta_band(page)}"""
    return layout(page, p["title"], p["description"], main, [crumbs_ld, app_jsonld(page), faq_jsonld(faq_items, page)])


def render_download(page):
    t = page.lang
    p = t["pages"]["download"]
    ui = t["ui"]
    v = page.vars()
    latest = page.site["releases"][0]
    crumbs, crumbs_ld = breadcrumbs(page, [(ui["nav"]["download"], None)])
    version = fill(p["version"], version=latest["version"], date=page.date(latest["date"]), min_os=v["min_os"])
    first = "".join(f"<li>{x}</li>" for x in p["first_launch"]["steps"])
    main = f"""    <div class="wrap">{crumbs}</div>
    <section class="page-hero download-hero">
      <div class="wrap narrow center">
        <img class="app-icon" src="{page.asset('icon.svg')}" alt="" width="112" height="112">
        <h1>{esc(p['h1'])}</h1>
        <p class="lead">{esc(p['lead'])}</p>
        <p class="thanks" hidden>{icon('sparkle')}<span>{esc(p['thanks'])} <a href="{DOWNLOAD}">{esc(p['retry'])}</a></span></p>
        <div class="cta center">
          <a class="btn primary lg" id="download-button" href="{DOWNLOAD}">{icon('download')}{esc(p['button'])}</a>
        </div>
        <p class="fine">{esc(version)} · <a href="{page.link(PAGES['changelog'])}">{esc(p['whats_new'])}</a></p>
      </div>
    </section>
    <section class="section tight">
      <div class="wrap">
        <div class="section-head"><h2>{esc(p['steps_title'])}</h2></div>
        {steps_list(p['steps'], 'steps four')}
      </div>
    </section>
    <section class="section soft">
      <div class="wrap split top">
        <div>
          <h2 class="h2" id="first-launch">{esc(p['first_launch']['title'])}</h2>
          <p>{p['first_launch']['text']}</p>
          <ol class="numbered">{first}</ol>
          <p class="fine">{p['first_launch']['why']}</p>
        </div>
        <div class="card">
          <h2 class="h3">{esc(p['requirements_title'])}</h2>
          {checks(p['requirements'], v)}
          <hr>
          <p class="fine">{esc(p['other'])} <a href="{RELEASES}">{esc(p['all_versions'])}</a></p>
          <p><a class="link-arrow" href="{page.link('help/getting-started/')}">{esc(p['guide'])}{icon('arrow')}</a></p>
        </div>
      </div>
    </section>"""
    return layout(page, p["title"], p["description"], main, [crumbs_ld, app_jsonld(page)])


def render_faq(page):
    t = page.lang
    p = t["pages"]["faq"]
    v = page.vars()
    crumbs, crumbs_ld = breadcrumbs(page, [(t["ui"]["nav"]["faq"], None)])
    by_id = {item[0]: item for item in p["all"]}
    groups = "".join(
        f'<h2 class="h3 faq-group">{esc(title)}</h2><div class="faq">{faq_list([by_id[i] for i in ids], page)}</div>'
        for title, ids in p["groups"])
    main = f"""    <div class="wrap">{crumbs}</div>
{page_head(p['eyebrow'], p['h1'], p['lead'])}
    <section class="section tight">
      <div class="wrap narrow">
        {groups}
        <div class="callout">{icon('mail')}<p>{fill(p['contact'], **v)}</p></div>
      </div>
    </section>"""
    return layout(page, p["title"], p["description"], main, [crumbs_ld, faq_jsonld(p["all"], page)])


def render_changelog(page):
    t = page.lang
    p = t["pages"]["changelog"]
    crumbs, crumbs_ld = breadcrumbs(page, [(t["ui"]["footer_links"]["changelog"], None)])
    entries = []
    for i, r in enumerate(page.site["releases"]):
        notes = p["notes"].get(r["version"])
        items = "".join(f"<li>{fill(n, **page.vars())}</li>" for n in notes) if notes else f"<li>{esc(r['notes'])}</li>"
        badge = f'<span class="badge">{esc(p["latest"])}</span>' if i == 0 else ""
        entries.append(f"""        <article class="release" id="v{r['version']}">
          <div class="release-meta"><h2>{esc(r['version'])}{badge}</h2><time datetime="{r['date'].isoformat()}">{esc(page.date(r['date']))}</time></div>
          <ul>{items}</ul>
        </article>""")
    main = f"""    <div class="wrap">{crumbs}</div>
{page_head(p['eyebrow'], p['h1'], p['lead'])}
    <section class="section tight">
      <div class="wrap narrow timeline">
{chr(10).join(entries)}
        <p class="fine center"><a href="{RELEASES}">{esc(p['all'])}</a></p>
      </div>
    </section>"""
    return layout(page, p["title"], p["description"], main, [crumbs_ld])


def article_list(page, articles):
    return "".join(
        f'<a class="card topic" href="{page.link(a["key"] + "/")}"><h3>{esc(a["title"])}</h3>'
        f'<p>{esc(a["description"])}</p><span class="link-arrow">{esc(page.lang["ui"]["read"])}{icon("arrow")}</span></a>'
        for a in articles)


def section_articles(page, section, exclude=None):
    return sorted((a for a in page.site["articles"][page.lang["file"]].values()
                   if a["section"] == section and a["key"] != exclude),
                  key=lambda a: (a["order"], a["title"]))


def render_section_index(page):
    t = page.lang
    p = t["pages"][page.key]
    ui = t["ui"]
    crumbs, crumbs_ld = breadcrumbs(page, [(ui["nav"][page.key], None)])
    articles = section_articles(page, page.key)
    extra = ""
    if page.key == "help":
        extra = f"""
        <div class="cards three help-links">
          <a class="card topic small" href="{page.link(PAGES['faq'])}"><div class="tile tone-1">{icon('help')}</div><h3>{esc(ui['nav']['faq'])}</h3><p>{esc(p['faq'])}</p></a>
          <a class="card topic small" href="{page.link(PAGES['changelog'])}"><div class="tile tone-2">{icon('history')}</div><h3>{esc(ui['footer_links']['changelog'])}</h3><p>{esc(p['changelog'])}</p></a>
          <a class="card topic small" href="{page.support_href()}"><div class="tile tone-3">{icon('mail')}</div><h3>{esc(ui['footer_links']['support'])}</h3><p>{esc(CONTACT or p['support'])}</p></a>
        </div>"""
    listing = {"@context": "https://schema.org", "@type": "ItemList",
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": page.url(a["key"] + "/"),
                                    "name": a["title"]} for i, a in enumerate(articles)]}
    main = f"""    <div class="wrap">{crumbs}</div>
{page_head(p['eyebrow'], p['h1'], p['lead'], narrow=False)}
    <section class="section tight">
      <div class="wrap">
        <div class="cards topics">{article_list(page, articles)}</div>{extra}
      </div>
    </section>"""
    return layout(page, p["title"], p["description"], main, [crumbs_ld, listing])


def render_article(page, article):
    t = page.lang
    ui = t["ui"]
    body = fill(article["body"], **page.vars())
    leftover = re.findall(r"\{link_\w+\}", body)
    if leftover:
        sys.exit(f"{t['file']}/{article['key']}: unknown links {leftover}")
    toc = []

    def add_id(match):
        attrs, text = match.group(1), match.group(2)
        found = re.search(r'id="([^"]+)"', attrs)
        ident = found.group(1) if found else slugify(strip_tags(text), f"s{len(toc) + 1}")
        if not found:
            attrs += f' id="{ident}"'
        toc.append((ident, strip_tags(text)))
        return f"<h2{attrs}>{text}</h2>"

    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", add_id, body)  # every h2 gets an id for "On this page"
    section = article["section"]
    trail = ([(ui["nav"][section], PAGES[section])] if section else []) + [(article.get("nav", article["title"]), None)]
    crumbs, crumbs_ld = breadcrumbs(page, trail)
    toc_html = ""
    if len(toc) >= 3:
        items = "".join(f'<li><a href="#{i}">{esc(label)}</a></li>' for i, label in toc)
        toc_html = f'<aside class="toc"><h2>{esc(ui["on_this_page"])}</h2><ol>{items}</ol></aside>'
    related = ""
    others = []
    if section:  # the next articles in order, starting over at the end, so that every article gets linked to
        ordered = section_articles(page, section)
        at = [a["key"] for a in ordered].index(article["key"])
        others = (ordered[at + 1:] + ordered[:at])[:3]
    if others:
        related = f"""
    <section class="section soft">
      <div class="wrap">
        <h2 class="h3">{esc(ui['related'])}</h2>
        <div class="cards three">{article_list(page, others)}</div>
      </div>
    </section>"""
    no_toc = "" if toc_html else " no-toc"
    main = f"""    <div class="wrap">{crumbs}</div>
    <div class="wrap article-grid{no_toc}">
      <div class="article-head">
        <h1>{esc(article['title'])}</h1>
        <p class="lead">{esc(article['description'])}</p>
        <p class="updated">{esc(ui['updated'])} <time datetime="{article['updated']}">{esc(page.date(article['updated']))}</time></p>
      </div>
      <article class="prose">
{body}
      </article>
      {toc_html}
    </div>{related}
{cta_band(page) if section else ''}"""
    jsonld = [crumbs_ld]
    if section:
        jsonld.append({
            "@context": "https://schema.org", "@type": "TechArticle" if section == "help" else "Article",
            "headline": article["title"], "description": article["description"],
            "inLanguage": t["html_lang"], "dateModified": article["updated"],
            "datePublished": article.get("published", article["updated"]),
            "author": {"@type": "Person", "name": OWNER}, "publisher": {"@type": "Person", "name": OWNER},
            "mainEntityOfPage": page.url(), "image": SITE + "assets/og-image.png",
        })
    return layout(page, f"{article['title']} — Pastedex", article["description"], main, jsonld)


def render_404(site):
    t = site["langs"][0]
    page = Page(site, t, "404", "", None)
    page.root = SITE  # served at any address and on both hosts, so links are absolute
    blocks = "".join(
        f'<div lang="{l["html_lang"]}"><h2 class="h3">{esc(l["ui"]["not_found"]["title"])}</h2><p>{esc(l["ui"]["not_found"]["text"])}</p>'
        f'<p><a class="btn ghost" href="{SITE}{l["prefix"]}">{esc(l["ui"]["not_found"]["home"])}</a></p></div>'
        for l in site["langs"])
    main = f"""    <section class="page-hero">
      <div class="wrap narrow center">
        <h1 class="big-404">404</h1>
        <div class="not-found">{blocks}</div>
      </div>
    </section>"""
    return layout(page, "404 — Pastedex", t["ui"]["not_found"]["text"], main, noindex=True)


def render_redirect(target):
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Pastedex</title>
<link rel="canonical" href="{target}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={target}"></head>
<body><a href="{target}">{target}</a></body></html>
"""


RENDERERS = {
    "home": render_home, "features": render_features, "pricing": render_pricing,
    "download": render_download, "faq": render_faq, "changelog": render_changelog,
    "help": render_section_index, "guides": render_section_index,
}


# --- Build ---------------------------------------------------------------------

MANIFEST = ".generated"


def main():
    global CONTACT
    os.chdir(HERE)
    CONTACT = load_contact()
    langs = [load_language(name) for name in LANGUAGES]
    problems = []
    for lang in langs[1:]:
        problems += compare_keys(langs[0], lang, lang["file"])
    articles = {lang["file"]: load_articles(lang) for lang in langs}
    all_keys = set().union(*(set(a) for a in articles.values()))
    for key in sorted(all_keys):
        sections = {articles[l["file"]][key]["section"] for l in langs if key in articles[l["file"]]}
        if sections - {None, "help", "guides"}:
            problems.append(f"article {key}: put it in content/articles/<lang>/help/ or guides/")
    if problems:
        sys.exit("Content problems:\n  " + "\n  ".join(problems))

    releases = load_releases()
    # The copyright year follows the newest release, so building the same
    # content always gives the same pages (release.sh relies on that).
    year = releases[0]["date"].year if releases else date.today().year
    site = {"langs": langs, "articles": articles, "releases": releases, "year": year}

    outputs, sitemap = {}, []
    for key, path in PAGES.items():
        for lang in langs:
            page = Page(site, lang, key, path, key if key in ("help", "guides") else None)
            outputs[lang["prefix"] + path + "index.html"] = RENDERERS[key](page)
        sitemap.append((path, releases[0]["date"].isoformat(), langs))
    for key in sorted(all_keys):
        path = key + "/"
        found = [l for l in langs if key in articles[l["file"]]]
        for lang in found:
            article = articles[lang["file"]][key]
            page = Page(site, lang, key, path, article["section"], found)
            outputs[lang["prefix"] + path + "index.html"] = render_article(page, article)
        sitemap.append((path, max(articles[l["file"]][key]["updated"] for l in found), found))
    for old, new in REDIRECTS.items():
        for lang in langs:
            outputs[lang["prefix"] + old] = render_redirect(SITE + lang["prefix"] + new)
    outputs["404.html"] = render_404(site)

    urls = []
    for path, lastmod, found in sitemap:
        alternates = "".join(
            f'\n    <xhtml:link rel="alternate" hreflang="{l["hreflang"]}" href="{SITE + l["prefix"] + path}"/>'
            for l in found)
        alternates += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE + found[0]["prefix"] + path}"/>'
        for lang in found:
            urls.append(f"  <url>\n    <loc>{SITE + lang['prefix'] + path}</loc>\n    <lastmod>{lastmod}</lastmod>{alternates}\n  </url>")
    outputs["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                              'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    outputs["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n"

    # Remove pages from the last build that no longer exist, then write.
    if os.path.exists(MANIFEST):
        for old in open(MANIFEST, encoding="utf-8").read().split():
            if old not in outputs and os.path.isfile(old):
                os.remove(old)
                folder = os.path.dirname(old)
                while folder and not os.listdir(folder):
                    os.rmdir(folder)
                    folder = os.path.dirname(folder)
    for path, text in outputs.items():
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    with open(MANIFEST, "w", encoding="utf-8") as f:
        f.write("\n".join(sorted(outputs)) + "\n")
    pages = sum(1 for p in outputs if p.endswith("index.html"))
    print(f"Built {pages} pages in {len(langs)} languages, latest version {releases[0]['version']}")
    if not CONTACT:
        print(f"Note: no support email set. Put it in {CONTACT_FILE} (one line) to show it on the site.")


if __name__ == "__main__":
    main()
