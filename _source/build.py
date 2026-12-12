#!/usr/bin/env python3
"""
Accvarium static site builder.

Generates every page in every language from:
  _source/site.json        contact details, language list, page list
  _source/i18n/<lang>.json all visible text, one file per language

Run from anywhere:   python _source/build.py
Output:              en/, tr/, fa/ folders and the root index.html

To add a language: copy i18n/en.json to i18n/<code>.json, translate it
(set meta.dir to "rtl" for right-to-left scripts), and add the code to
"languages" in site.json. Then run the build again.
"""
import json
import os
from html import escape

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
SITE = json.load(open(os.path.join(SRC, "site.json"), encoding="utf-8"))
LANGS = {c: json.load(open(os.path.join(SRC, "i18n", c + ".json"), encoding="utf-8")) for c in SITE["languages"]}
PAGES = SITE["pages"]
EMAIL = SITE["email"]
TEL = "tel:" + SITE["phone_e164"]
WA = "https://wa.me/" + SITE["whatsapp_number"]
PHONE = SITE["phone_display"]

FONTS = {
    "ltr": "https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700&display=swap",
    "rtl": "https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700&display=swap",
}

ICONS = {
    "ledger": '<path d="M4 4h12a4 4 0 0 1 4 4v12H8a4 4 0 0 1-4-4V4z"/><path d="M8 9h8M8 13h8M8 17h5"/>',
    "chart": '<path d="M4 20V4M4 20h16"/><path d="M8 16v-4M12 16V9M16 16V6"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    "flow": '<rect x="3" y="4" width="6" height="5" rx="1.5"/><rect x="15" y="15" width="6" height="5" rx="1.5"/><path d="M6 9v3a3 3 0 0 0 3 3h6"/>',
    "puzzle": '<path d="M10 4a2 2 0 1 1 4 0v2h4v4h-2a2 2 0 1 0 0 4h2v4h-4v-2a2 2 0 1 0-4 0v2H6v-4h2a2 2 0 1 0 0-4H6V6h4z"/>',
    "ai": '<rect x="5" y="5" width="14" height="14" rx="3"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/><path d="M9.5 15l1.8-6h1.4l1.8 6M10.2 13h3.6"/>',
    "edu": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c2 2 10 2 12 0v-5M22 9v6"/>',
    "code": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M10 10l-2 2 2 2M14 10l2 2-2 2"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M8 7h7M8 11h5"/>',
    "play": '<rect x="2.5" y="5" width="19" height="14" rx="3"/><path d="M10 9.5v5l4.5-2.5z"/>',
    "cloud": '<path d="M7 18a4.5 4.5 0 0 1-.6-8.96A6 6 0 0 1 18 9.5a4 4 0 0 1-.5 8.5z"/><path d="M12 11v5M9.8 13.8L12 16l2.2-2.2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2"/>',
    "whatsapp": '<path d="M4 20l1.3-4A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c.3 2 2.5 4.2 4.5 4.5l1-1.2 1.8.8c-.3 1-1.2 1.7-2.3 1.4A7 7 0 0 1 8.3 10c-.3-1.1.4-2 1.4-2.3l.8 1.8z"/>',
    "youtube": '<rect x="2.5" y="5" width="19" height="14" rx="4"/><path d="M10 9.5v5l4.5-2.5z"/>',
}


def svg(name, cls=""):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def icon(name):
    return f'<div class="card-icon" aria-hidden="true">{svg(name)}</div>'


def e(s):
    """Escape plain text."""
    return escape(s, quote=True)


# ---------------------------------------------------------------- shared parts

def head(lang, page, t):
    p = t["pages"][page]
    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{c}" href="../{c}/{page}.html">' for c in LANGS)
    return f'''<!DOCTYPE html>
<html lang="{t["meta"]["lang"]}" dir="{t["meta"]["dir"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(p["title"])}</title>
  <meta name="description" content="{e(p["description"])}">
  <meta name="theme-color" content="#0E0758">
{alternates}
  <link rel="alternate" hreflang="x-default" href="../{SITE["default_language"]}/{page}.html">
  <link rel="icon" href="../assets/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon-32.png">
  <link rel="apple-touch-icon" href="../assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTS[t["meta"]["dir"]]}" rel="stylesheet">
  <link rel="stylesheet" href="../css/styles.css">
  <script>try{{if(!sessionStorage.getItem("accvarium-intro")&&!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("intro-on")}}catch(e){{}}</script>
</head>'''


def lang_switcher(lang, page, t):
    c = t["common"]
    items = []
    for code, lt in LANGS.items():
        cur = ' aria-current="true"' if code == lang else ""
        items.append(
            f'<li><a href="../{code}/{page}.html" hreflang="{code}" lang="{code}" data-lang="{code}"{cur}>'
            f'<span class="lang-short">{lt["meta"]["short"]}</span>{e(lt["meta"]["name"])}</a></li>')
    return f'''<div class="lang">
        <button class="lang-toggle" type="button" aria-expanded="false" aria-controls="lang-menu" aria-label="{e(c["language"])}: {e(t["meta"]["name"])}">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/></svg>
          <span>{t["meta"]["short"]}</span>
        </button>
        <ul class="lang-menu" id="lang-menu">{"".join(items)}</ul>
      </div>'''


def header(lang, page, t):
    c = t["common"]
    nav = "".join(
        f'<li><a href="{p}.html"{" aria-current=\"page\"" if p == page else ""}>{e(c["nav"][p])}</a></li>' for p in PAGES)
    return f'''<body>
  <a class="skip-link" href="#main">{e(c["skip"])}</a>
  <div class="intro" id="intro">
    <div class="intro-atmos" aria-hidden="true"></div>
    <div class="intro-flow intro-flow--a" aria-hidden="true"></div>
    <div class="intro-flow intro-flow--b" aria-hidden="true"></div>
    <canvas class="intro-particles" aria-hidden="true"></canvas>
    <div class="intro-haze" aria-hidden="true"></div>
    <div class="intro-stage" aria-hidden="true">
      <div class="intro-logo"><div class="intro-logo-inner">
        <img src="../assets/accvarium-wordmark-540.webp" srcset="../assets/accvarium-wordmark-540.webp 540w, ../assets/accvarium-wordmark.webp 1084w" sizes="(max-width: 640px) 78vw, 540px" alt="" width="1084" height="231" decoding="async">
        <span class="intro-sheen"></span>
      </div></div>
      <div class="intro-reflection"><img src="../assets/accvarium-wordmark-540.webp" alt="" width="1084" height="231"></div>
      <div class="intro-floor"></div>
    </div>
    <button class="intro-skip" type="button">{e(c["skip_intro"])}</button>
  </div>
  <header class="site-header">
    <div class="container">
      <a class="brand" href="index.html" aria-label="Accvarium">
        <picture><source type="image/webp" srcset="../assets/accvarium-wordmark-540.webp 540w, ../assets/accvarium-wordmark.webp 1084w" sizes="200px"><img src="../assets/accvarium-wordmark-540.png" alt="{e(c["logo_alt"])}" width="1084" height="231"></picture>
      </a>
      <div class="header-actions">
        <nav class="site-nav" id="site-nav" aria-label="Main">
          <ul class="nav-list">
            {nav}
            <li class="nav-cta"><a class="btn btn--primary" href="contact.html">{e(c["nav_cta"])}</a></li>
          </ul>
        </nav>
        {lang_switcher(lang, page, t)}
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav"><span></span><span class="visually-hidden">{e(c["menu"])}</span></button>
      </div>
    </div>
  </header>
  <main id="main">'''


def footer(lang, page, t):
    c = t["common"]
    return f'''  </main>
  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <picture><source type="image/webp" srcset="../assets/accvarium-wordmark-540.webp 540w, ../assets/accvarium-wordmark.webp 1084w" sizes="220px"><img src="../assets/accvarium-wordmark-540.png" alt="{e(c["logo_alt"])}" width="1084" height="231" loading="lazy"></picture>
          <p>{e(c["footer_about"])}</p>
        </div>
        <div>
          <h4>{e(c["footer_company"])}</h4>
          <ul>{"".join(f'<li><a href="{p}.html">{e(c["nav"][p])}</a></li>' for p in PAGES)}</ul>
        </div>
        <div>
          <h4>{e(c["footer_areas"])}</h4>
          <ul>
            <li><a href="solutions.html">{e(c["area_finance"])}</a></li>
            <li><a href="products.html#technology">{e(c["area_tech"])}</a></li>
            <li><a href="products.html#education">{e(c["area_edu"])}</a></li>
          </ul>
        </div>
        <div>
          <h4>{e(c["footer_contact"])}</h4>
          <ul class="footer-contact">
            <li><a href="mailto:{EMAIL}">{svg("mail", "i")}<span dir="ltr">{EMAIL}</span></a></li>
            <li><a href="{TEL}">{svg("phone", "i")}<span dir="ltr">{PHONE}</span></a></li>
            <li><a href="{WA}" target="_blank" rel="noopener">{svg("whatsapp", "i")}<span>{e(c["whatsapp"])}</span></a></li>
            <li class="yt-only" hidden><a href="#" data-yt-channel target="_blank" rel="noopener">{svg("youtube", "i")}<span>YouTube</span></a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>&copy; <span id="year">2026</span> Accvarium. {e(c["rights"])}</span>
        <span>{e(c["tagline"])}</span>
      </div>
    </div>
  </footer>
  <script src="../js/youtube.js"></script>
  <script src="../js/main.js"></script>
</body>
</html>
'''


def cta(t):
    c = t["common"]
    return f'''    <section class="section section--white">
      <div class="container">
        <div class="cta-band">
          <div>
            <h2>{e(c["cta_title"])}</h2>
            <p>{e(c["cta_text"])}</p>
          </div>
          <div class="btn-row">
            <a class="btn btn--primary" href="contact.html">{e(c["cta_button"])}</a>
            <a class="btn btn--ghost" href="{WA}" target="_blank" rel="noopener">{svg("whatsapp", "i")}{e(c["whatsapp"])}</a>
          </div>
        </div>
      </div>
    </section>'''


def page_hero(p):
    return f'''    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">{e(p["hero_eyebrow"])}</span>
        <h1>{e(p["hero_title"])}</h1>
        <p class="lead">{e(p["hero_lead"])}</p>
      </div>
    </section>'''


def section_head(eyebrow, title, lead=None, center=False):
    cls = "section-head section-head--center" if center else "section-head"
    lead_html = f'\n          <p class="lead">{e(lead)}</p>' if lead else ""
    return f'''        <div class="{cls}">
          <span class="eyebrow">{e(eyebrow)}</span>
          <h2>{e(title)}</h2>{lead_html}
        </div>'''


def steps(items):
    return '<div class="steps">' + "".join(
        f'<div class="step"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in items) + "</div>"


def values(items, cols=2):
    return f'<div class="grid grid--{cols}">' + "".join(
        f'<div class="value"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in items) + "</div>"


def youtube_block(t, limit=None):
    """Container filled at runtime from js/youtube.js."""
    c = t["common"]
    lim = f' data-limit="{limit}"' if limit else ""
    return f'''<div class="video-grid" data-videos{lim}
             data-lang="{t["meta"]["lang"]}"
             data-watch="{e(c["yt_watch"])}"
             data-soon-title="{e(c["yt_soon_title"])}"
             data-soon-text="{e(c["yt_soon_text"])}"></div>'''


def channel_button(t, cls="btn btn--primary"):
    c = t["common"]
    return (f'<a class="{cls}" href="#" data-yt-channel target="_blank" rel="noopener" '
            f'data-soon="{e(c["yt_channel_soon"])}">{svg("youtube", "i")}<span>{e(c["yt_channel"])}</span></a>')


# ---------------------------------------------------------------- pages

def page_index(t):
    p, c = t["pages"]["index"], t["common"]
    meta = "".join(f'<div><strong>{e(a)}</strong>{e(b)}</div>' for a, b in p["hero_meta"])
    areas = "".join(
        f'<article class="card card--area">{icon(a["icon"])}<h3>{e(a["title"])}</h3><p>{e(a["text"])}</p>'
        f'<a class="arrow-link" href="{a["href"]}">{e(c["learn_more"])}</a></article>' for a in p["areas"])
    return f'''    <section class="hero">
      <div class="container">
        <div>
          <span class="eyebrow">{e(p["hero_eyebrow"])}</span>
          <h1>{p["hero_title"]}</h1>
          <p class="lead">{e(p["hero_lead"])}</p>
          <div class="btn-row">
            <a class="btn btn--primary" href="contact.html">{e(p["hero_primary"])}</a>
            <a class="btn btn--ghost" href="#education">{e(p["hero_secondary"])}</a>
          </div>
          <div class="hero-meta">{meta}</div>
        </div>
        <div class="hero-logo">
          <picture><source type="image/webp" srcset="../assets/accvarium-wordmark-540.webp 540w, ../assets/accvarium-wordmark.webp 1084w" sizes="(max-width: 960px) 80vw, 520px"><img src="../assets/accvarium-wordmark.png" alt="{e(c["logo_alt"])}" width="1084" height="231"></picture>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
{section_head(p["areas_eyebrow"], p["areas_title"], p["areas_lead"])}
        <div class="grid grid--3">{areas}</div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
{section_head(p["steps_eyebrow"], p["steps_title"])}
        {steps(p["steps"])}
      </div>
    </section>

    <section class="section section--lavender">
      <div class="container split">
        <div>
          <span class="eyebrow">{e(p["why_eyebrow"])}</span>
          <h2>{e(p["why_title"])}</h2>
          <p class="lead">{e(p["why_lead"])}</p>
          <a class="arrow-link" href="about.html">{e(p["why_link"])}</a>
        </div>
        {values(p["values"])}
      </div>
    </section>

    <section class="section section--white" id="education">
      <div class="container">
        <div class="section-head-row">
{section_head(p["edu_eyebrow"], p["edu_title"], p["edu_lead"])}
          <div class="btn-row">{channel_button(t)}<a class="btn btn--outline" href="products.html#education">{e(p["edu_all"])}</a></div>
        </div>
        {youtube_block(t, 3)}
      </div>
    </section>

{cta(t)}'''


def page_products(t):
    p, c = t["pages"]["products"], t["common"]
    tech = "".join(
        f'<article class="card">{icon(x["icon"])}<span class="tag">{e(c["status_dev"])}</span>'
        f'<h3>{e(x["title"])}</h3><p>{e(x["text"])}</p></article>' for x in p["tech"])
    edu = "".join(
        f'<article class="card">{icon(x["icon"])}<h3>{e(x["title"])}</h3><p>{e(x["text"])}</p></article>' for x in p["edu"])
    return f'''{page_hero(p)}

    <section class="section" id="technology">
      <div class="container">
{section_head(p["tech_eyebrow"], p["tech_title"], p["tech_lead"])}
        <p class="notice">{e(p["tech_note"])}</p>
        <div class="grid grid--4">{tech}</div>
        <p class="after-grid"><a class="arrow-link" href="contact.html">{e(p["tech_cta"])}</a></p>
      </div>
    </section>

    <section class="section section--lavender" id="education">
      <div class="container">
{section_head(p["edu_eyebrow"], p["edu_title"], p["edu_lead"])}
        <div class="grid grid--4">{edu}</div>
      </div>
    </section>

    <section class="section section--white" id="videos">
      <div class="container">
        <div class="section-head-row">
          <div class="section-head">
            <span class="eyebrow">YouTube</span>
            <h2>{e(p["videos_title"])}</h2>
            <p class="lead">{e(p["videos_lead"])}</p>
          </div>
          <div class="btn-row">{channel_button(t)}</div>
        </div>
        {youtube_block(t)}
      </div>
    </section>

{cta(t)}'''


def page_solutions(t):
    p, c = t["pages"]["solutions"], t["common"]
    services = "".join(
        f'<article class="card">{icon(x["icon"])}<h3>{e(x["title"])}</h3><p>{e(x["text"])}</p></article>' for x in p["services"])
    services += (f'<article class="card card--navy card--help"><h3>{e(p["help_title"])}</h3><p>{e(p["help_text"])}</p>'
                 f'<a class="btn btn--primary" href="contact.html">{e(c["cta_button"])}</a></article>')
    inds = "".join(f'<div class="card"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in p["industries"])
    return f'''{page_hero(p)}

    <section class="section">
      <div class="container">
{section_head(p["services_eyebrow"], p["services_title"])}
        <div class="grid grid--3">{services}</div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="container">
{section_head(p["steps_eyebrow"], p["steps_title"])}
        {steps(p["steps"])}
      </div>
    </section>

    <section class="section section--lavender">
      <div class="container">
{section_head(p["ind_eyebrow"], p["ind_title"], p["ind_lead"], center=True)}
        <div class="grid grid--4">{inds}</div>
      </div>
    </section>

{cta(t)}'''


def page_about(t):
    p, c = t["pages"]["about"], t["common"]
    home = t["pages"]["index"]
    story = "".join(f"<p>{e(s)}</p>" for s in p["story"])
    pillars = "".join(
        f'<article class="card">{icon(a["icon"])}<h3>{e(a["title"])}</h3><p>{e(a["text"])}</p>'
        f'<a class="arrow-link" href="{a["href"]}">{e(c["learn_more"])}</a></article>' for a in home["areas"])
    promise = "".join(f"<li>{e(x)}</li>" for x in p["promise"])
    return f'''{page_hero(p)}

    <section class="section">
      <div class="container split">
        <div>
          <span class="eyebrow">{e(p["story_eyebrow"])}</span>
          <h2>{e(p["story_title"])}</h2>
          <p class="lead">{e(p["story_lead"])}</p>
        </div>
        <div class="prose">{story}</div>
      </div>
    </section>

    <section class="section section--lavender">
      <div class="container">
{section_head(p["pillars_eyebrow"], p["pillars_title"])}
        <div class="grid grid--3">{pillars}</div>
      </div>
    </section>

    <section class="section section--white">
      <div class="container">
{section_head(p["values_eyebrow"], p["values_title"])}
        {values(p["values"], 4)}
      </div>
    </section>

    <section class="section section--navy">
      <div class="container split">
        <div>
          <span class="eyebrow">{e(p["promise_eyebrow"])}</span>
          <p class="quote">{e(p["quote"])}</p>
          <p class="quote-by">{e(p["quote_by"])}</p>
        </div>
        <ul class="checklist">{promise}</ul>
      </div>
    </section>

{cta(t)}'''


def page_contact(t):
    p, c = t["pages"]["contact"], t["common"]
    opts = "".join(f"<option>{e(o)}</option>" for o in p["interests"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"])
    return f'''{page_hero(p)}

    <section class="section">
      <div class="container contact-grid">
        <form class="form" id="contact-form" novalidate data-email="{EMAIL}" data-subject="{e(p["mail_subject"])}">
          <h2 class="form-title">{e(p["form_title"])}</h2>
          <div class="form-row">
            <div class="field"><label for="name">{e(p["name"])}</label><input id="name" name="name" type="text" autocomplete="name" required><p class="field-error">{e(p["name_err"])}</p></div>
            <div class="field"><label for="email">{e(p["email"])}</label><input id="email" name="email" type="email" autocomplete="email" dir="ltr" required><p class="field-error">{e(p["email_err"])}</p></div>
          </div>
          <div class="field"><label for="phone">{e(p["phone"])} <span class="opt">{e(p["optional"])}</span></label><input id="phone" name="phone" type="tel" autocomplete="tel" dir="ltr"></div>
          <div class="field">
            <label for="interest">{e(p["interest"])}</label>
            <select id="interest" name="interest" required>
              <option value="">{e(p["interest_placeholder"])}</option>{opts}
            </select>
            <p class="field-error">{e(p["interest_err"])}</p>
          </div>
          <div class="field"><label for="message">{e(p["message"])}</label><textarea id="message" name="message" required></textarea><p class="field-error">{e(p["message_err"])}</p></div>
          <label class="consent"><input type="checkbox" id="consent" name="consent"> <span>{e(p["consent"])}</span></label>
          <p class="consent-error" id="consent-error" hidden>{e(p["consent_err"])}</p>
          <button class="btn btn--primary" type="submit">{e(p["submit"])}</button>
          <p class="form-note">{e(p["form_note"])}</p>
          <div class="form-success" id="form-success" tabindex="-1" role="status">{p["success"]} <a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></div>
        </form>

        <aside class="contact-info">
          <div class="card">{icon("mail")}<h3>{e(p["email_title"])}</h3><p><a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></p></div>
          <div class="card">{icon("phone")}<h3>{e(p["phone_title"])}</h3>
            <p><a href="{TEL}" dir="ltr">{PHONE}</a></p>
            <div class="btn-row btn-row--compact">
              <a class="btn btn--whatsapp" href="{WA}" target="_blank" rel="noopener">{svg("whatsapp", "i")}{e(c["whatsapp"])}</a>
              <a class="btn btn--outline" href="{TEL}">{svg("phone", "i")}{e(c["call"])}</a>
            </div>
          </div>
          <div class="card">{icon("youtube")}<h3>{e(p["yt_title"])}</h3><p>{e(p["yt_text"])}</p>
            <div class="btn-row btn-row--compact">{channel_button(t, "btn btn--outline")}</div>
          </div>
        </aside>
      </div>
    </section>

    <section class="section section--lavender">
      <div class="container">
{section_head(p["faq_eyebrow"], p["faq_title"], center=True)}
        <div class="faq">{faq}</div>
      </div>
    </section>'''


BUILDERS = {"index": page_index, "products": page_products, "solutions": page_solutions,
            "about": page_about, "contact": page_contact}


def check_keys(ref, other, path=""):
    """Warn if a translation is missing keys that English has."""
    missing = []
    if isinstance(ref, dict):
        for k, v in ref.items():
            if k not in other:
                missing.append(path + k)
            else:
                missing += check_keys(v, other[k], path + k + ".")
    elif isinstance(ref, list) and isinstance(other, list) and len(ref) != len(other):
        missing.append(path.rstrip(".") + f" (list length {len(other)} vs {len(ref)})")
    return missing


def root_redirect():
    langs = list(LANGS)
    links = " · ".join(f'<a href="{c}/index.html" hreflang="{c}">{e(LANGS[c]["meta"]["name"])}</a>' for c in langs)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Accvarium</title>
  <link rel="icon" href="assets/favicon.ico" sizes="any">
  <script>
    (function () {{
      var langs = {json.dumps(langs)}, pick = "{SITE["default_language"]}";
      try {{
        var saved = localStorage.getItem("accvarium-lang");
        if (saved && langs.indexOf(saved) > -1) pick = saved;
        else {{
          var nav = (navigator.languages || [navigator.language || ""]);
          for (var i = 0; i < nav.length; i++) {{
            var c = String(nav[i]).slice(0, 2).toLowerCase();
            if (langs.indexOf(c) > -1) {{ pick = c; break; }}
          }}
        }}
      }} catch (e) {{}}
      location.replace(pick + "/index.html");
    }})();
  </script>
  <style>body{{font-family:system-ui,sans-serif;background:#0E0758;color:#fff;display:grid;place-items:center;min-height:100vh;margin:0}}a{{color:#06BBFE}}</style>
</head>
<body>
  <p>{links}</p>
</body>
</html>
'''


def legacy_redirect(page):
    target = f'{SITE["default_language"]}/{page}.html'
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Accvarium</title>'
            f'<meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"></head>'
            f'<body><a href="{target}">Accvarium</a></body></html>\n')


def main():
    ref = LANGS[SITE["default_language"]]
    for code, t in LANGS.items():
        for m in check_keys(ref, t):
            print(f"WARNING [{code}] missing: {m}")
    count = 0
    for code, t in LANGS.items():
        os.makedirs(os.path.join(ROOT, code), exist_ok=True)
        for page in PAGES:
            html = head(code, page, t) + "\n" + header(code, page, t) + "\n" + BUILDERS[page](t) + "\n" + footer(code, page, t)
            with open(os.path.join(ROOT, code, page + ".html"), "w", encoding="utf-8") as f:
                f.write(html)
            count += 1
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(root_redirect())
    for page in PAGES:
        if page != "index":
            with open(os.path.join(ROOT, page + ".html"), "w", encoding="utf-8") as f:
                f.write(legacy_redirect(page))
    print(f"Built {count} pages in {len(LANGS)} languages.")


if __name__ == "__main__":
    main()
