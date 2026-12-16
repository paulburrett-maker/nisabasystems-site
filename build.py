#!/usr/bin/env python3
"""Builds the nisabasystems.com pages from the content in this folder.

Run:  python3 build.py
Then commit the generated folders. GitHub Pages serves them as they are; there is no other build step.

Edit the settings just below, the page text in pages.py, and each app's text in content/*.py.
"""
import html
import os
import shutil
from datetime import date

import pages
from content import backup, vault

# ---- Settings -------------------------------------------------------------
SITE = "https://nisabasystems.com"
COMPANY = "Nisaba Systems"
SUPPORT_EMAIL = "support@nisabasystems.com"
CONTACT_EMAIL = "hello@nisabasystems.com"
# Leave empty to send tickets as a ready-made email. To receive them through a form
# service instead (for example Formspree), paste its form address here.
FORM_ENDPOINT = ""
APPS = [backup, vault]
# ---------------------------------------------------------------------------

ROOT = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIRS = ["about", "apps", "support", "contact", "privacy", "terms", "rurusafe"] + [a.SLUG for a in APPS]

LOGO = (
    '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="2" y="2" width="28" height="28" rx="8" fill="var(--accent)"/>'
    '<path d="M9 11h9l-2 2.2H9zM9 15.4h14l-2 2.2H9zM9 19.8h7l-2 2.2H9z" fill="var(--paper)"/></svg>'
)

CUR = ' aria-current="page"'
NAV = [("/", "Home"), ("/apps/", "Apps"), ("/about/", "About"), ("/support/", "Support"), ("/contact/", "Contact")]


def esc(s):
    return html.escape(s, quote=True)


def layout(path, title, description, body, section=None):
    nav = "".join(
        f'<li><a href="{href}"{CUR if (section or path) == href else ""}>{label}</a></li>'
        for href, label in NAV
    )
    app_links = "".join(f'<li><a href="/{a.SLUG}/">{a.NAME}</a></li>' for a in APPS)
    full_title = f"{title} · {COMPANY}" if title != COMPANY else COMPANY
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="site"><div class="wrap">
<a class="brand" href="/">{LOGO}<span>{COMPANY}</span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="main-nav">Menu</button>
<nav class="main" id="main-nav" aria-label="Main"><ul>{nav}</ul></nav>
</div></header>
<main id="content">
{body}
</main>
<footer class="site"><div class="wrap">
<div class="cols">
<div><a class="brand" href="/">{LOGO}<span>{COMPANY}</span></a>
<p>Private, ad-free apps that keep your things on your phone and in your own storage.</p></div>
<div><h4>Apps</h4><ul>{app_links}<li><a href="/apps/">All apps</a></li></ul></div>
<div><h4>Help</h4><ul><li><a href="/support/">Support</a></li><li><a href="/support/#ticket">Raise a ticket</a></li><li><a href="/contact/">Contact</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="/about/">About</a></li><li><a href="/privacy/">Privacy</a></li><li><a href="/terms/">Terms</a></li></ul></div>
</div>
<p class="small">© {date.today().year} {COMPANY}. This site uses no cookies, no analytics and no trackers.</p>
</div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


REDIRECTS = {
    "/rurusafe/": "/vault/",
    "/rurusafe/help/": "/vault/help/",
    "/rurusafe/faq/": "/vault/faq/",
    "/rurusafe/privacy/": "/vault/privacy/",
}


def redirect_page(new):
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title>'
            f'<link rel="canonical" href="{SITE}{new}"><meta name="robots" content="noindex">'
            f'<meta http-equiv="refresh" content="0; url={new}"></head>'
            f'<body><p>This page has moved to <a href="{new}">{SITE}{new}</a>.</p></body></html>')


def write(path, content):
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)
    return out


def app_subnav(app, current):
    items = [(f"/{app.SLUG}/", "Overview"), (f"/{app.SLUG}/help/", "Help guide"),
             (f"/{app.SLUG}/faq/", "FAQ"), (f"/{app.SLUG}/privacy/", "Privacy policy"),
             (f"/support/?app={app.NAME.replace(' ', '+')}#ticket", "Get support")]
    links = "".join(f'<a href="{h}"{CUR if h == current else ""}>{t}</a>' for h, t in items)
    return f'<nav class="subnav" aria-label="{esc(app.NAME)}">{links}</nav>'


def app_pages(app):
    s = app.SLUG
    head = lambda cur, h1, lead: (
        f'<div class="wrap narrow"><p class="eyebrow">{esc(app.NAME)}</p><h1>{h1}</h1>'
        f'<p class="lead">{lead}</p>{app_subnav(app, cur)}'
    )
    # Overview
    body = head(f"/{s}/", esc(app.HEADLINE), app.LEAD) + app.OVERVIEW + "</div>"
    yield f"/{s}/", layout(f"/{s}/", app.NAME, app.SUMMARY, body, "/apps/")

    # Help guide
    toc = "".join(f'<li><a href="#{sec_id}">{esc(sec_title)}</a></li>' for sec_id, sec_title, _ in app.HELP)
    secs = ""
    for sec_id, sec_title, topics in app.HELP:
        secs += f'<section class="help-section" id="{sec_id}"><h2>{esc(sec_title)}</h2>'
        for tid, ttitle, tbody in topics:
            secs += f'<details class="topic" id="{tid}"><summary>{esc(ttitle)}</summary><div class="body">{tbody}</div></details>'
        secs += "</section>"
    body = (
        head(f"/{s}/help/", "Help guide", f"Everything {esc(app.NAME)} does, and how to use it. Tap a topic to open it.")
        + '<div class="help-tools"><input id="help-search" type="search" placeholder="Search the guide" aria-label="Search the help guide">'
        + '<button class="btn ghost" id="help-toggle" type="button">Open all</button></div>'
        + f'<details class="topic"><summary>Contents</summary><div class="body"><ul>{toc}</ul></div></details>'
        + secs
        + '<p class="no-results muted">Nothing matched. Try another word, or <a href="/support/#ticket">ask us</a>.</p>'
        + f'<p class="muted" style="margin-top:36px">Still stuck? <a href="/support/?app={app.NAME.replace(" ", "+")}#ticket">Raise a support ticket</a>.</p></div>'
    )
    yield f"/{s}/help/", layout(f"/{s}/help/", f"{app.NAME} help guide", f"How to use {app.NAME}.", body, "/apps/")

    # FAQ
    faq = "".join(f'<details class="topic"><summary>{esc(q)}</summary><div class="body">{a}</div></details>' for q, a in app.FAQ)
    body = head(f"/{s}/faq/", "Questions and answers", "Short answers to the things people ask most.") + faq + "</div>"
    yield f"/{s}/faq/", layout(f"/{s}/faq/", f"{app.NAME} FAQ", f"Common questions about {app.NAME}.", body, "/apps/")

    # Privacy policy
    pol = "".join(f"<h2>{esc(h)}</h2>{b}" for h, b in app.PRIVACY)
    body = (
        head(f"/{s}/privacy/", "Privacy policy", f"Last updated {app.PRIVACY_DATE}.")
        + f'<div class="policy">{pol}</div></div>'
    )
    yield f"/{s}/privacy/", layout(f"/{s}/privacy/", f"{app.NAME} privacy policy", f"How {app.NAME} handles your information.", body, "/apps/")


def main():
    for d in OUTPUT_DIRS:
        # Generated folders only. Never name a page after a source folder (content, assets).
        assert d not in ("content", "assets"), d
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
    ctx = dict(SUPPORT_EMAIL=SUPPORT_EMAIL, CONTACT_EMAIL=CONTACT_EMAIL, FORM_ENDPOINT=FORM_ENDPOINT,
               COMPANY=COMPANY, APPS=APPS)
    built = []
    for path, title, desc, body, section in pages.all_pages(ctx):
        built.append(write(path, layout(path, title, desc, body, section)))
    for app in APPS:
        for path, content in app_pages(app):
            built.append(write(path, content))
    # Old addresses: RuruSafe became Nisaba Vault. Keep these so links in older builds still work.
    for old, new in REDIRECTS.items():
        write(old, redirect_page(new))
    # 404, robots, sitemap
    p404 = pages.not_found()
    write("/404.html", layout("/404.html", "Page not found", "Page not found.", p404))
    urls = [p for p, *_ in pages.all_pages(ctx)] + [p for a in APPS for p, _ in app_pages(a)]
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    with open(os.path.join(ROOT, "assets", "logo.svg"), "w") as f:
        f.write(LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')
                .replace("var(--accent)", "#1f5f5b").replace("var(--paper)", "#fbfaf7"))
    print(f"Built {len(built) + 1} pages.")


if __name__ == "__main__":
    main()
