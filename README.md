# Accvarium website (v2, three languages, local preview, not deployed)

Open `index.html` to preview. It sends visitors to their saved or browser language
(English, Turkish or Persian). Pages live in `en/`, `tr/` and `fa/`.

## Where to edit things
| What | File |
|---|---|
| YouTube channel link and videos | `js/youtube.js` (instructions inside; no rebuild needed) |
| Any text, in any language | `_source/i18n/en.json`, `tr.json`, `fa.json`, then rebuild |
| Email, phone, WhatsApp, language list | `_source/site.json`, then rebuild |
| Page layouts | `_source/build.py`, then rebuild |
| Colors, fonts, spacing | `css/styles.css` (tokens at the top) |

Rebuild all 15 pages: `python _source/build.py` (Python 3, no packages needed).
Add a language: copy `en.json` to `<code>.json`, translate, add the code in `site.json`, rebuild.
The `_source/` and `previews/` folders don't need to be uploaded when the site is deployed.

## Brand
Navy #0E0758 · Violet Magenta #A209D2 · Cyan #06BBFE · Lavender #F2EEFD · Ink #1A1440
Fonts: Manrope (English, Turkish) · Vazirmatn (Persian; B Nazanin is used as a fallback if installed).
Logo (current): assets/accvarium-logo-2.jpeg (original file). Header and footer use
assets/accvarium-wordmark*.png/.webp: the same artwork with only its background removed.
Favicon: the "A" letter of the wordmark on navy. The older logo (accvarium-logo.png.jpeg) is no longer used.

## Intro animation
Plays once per browser session on the first page a visitor opens (any page), lasts about 6 s (slow, dreamy reveal),
has a Skip button (Esc also skips), and never plays for visitors with "reduce motion" turned on.
It is pure CSS; page content stays in the HTML for search engines. Styles: end of css/styles.css.
To see it again while testing, close the tab or open a private window.

## Notes
- The contact form opens the visitor's email app with the message addressed to accvarium.co@gmail.com.
- Software, AI and ERP are labelled "In development" in every language.
