#!/usr/bin/env python3
"""
BZ Chemical: static page generator.

Builds every HTML page of the site from the files in /content, so the header,
footer, menus and product data stay identical on every page.

    python3 scripts/build.py          (run from anywhere)

You only need this if you change the content JSON files. The generated
.html files are already included and can be uploaded as they are.
"""
import json, os, html, urllib.parse, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://www.bzchemical.com/"

def load(name):
    with open(os.path.join(ROOT, "content", name), encoding="utf-8") as f:
        return json.load(f)

SITE = load("site.json")
PAGES = load("pages.json")
PRODUCTS = load("products.json")
PARTNERS = load("partners.json")
C = SITE["company"]
CATS = PRODUCTS["categories"]

def e(s):
    return html.escape(s or "", quote=True)

# --------------------------------------------------------------------------
# Icons (inline SVG sprite, 24px grid, line style)
# --------------------------------------------------------------------------
ICONS = {
    # UI
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.8 2z"/>',
    "fax": '<path d="M6 9V3h12v6"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 14h12v7H6z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    "arrow-left": '<path d="M19 12H5"/><path d="m11 18-6-6 6-6"/>',
    "arrow-up": '<path d="M12 19V5"/><path d="m5 12 7-7 7 7"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
    "close": '<path d="M18 6 6 18M6 6l12 12"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "search": '<circle cx="11" cy="11" r="7.5"/><path d="m21 21-4.3-4.3"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "layers": '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
    "award": '<circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "flask": '<path d="M9 2h6"/><path d="M10 2v6.5L4.6 18.3A2.5 2.5 0 0 0 6.8 22h10.4a2.5 2.5 0 0 0 2.2-3.7L14 8.5V2"/><path d="M7 15h10"/>',
    "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/><path d="M2 13h20"/>',
    "send": '<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/>',
    "building": '<path d="M4 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18"/><path d="M16 10h2a2 2 0 0 1 2 2v10"/><path d="M2 22h20"/><path d="M8 6h4M8 10h4M8 14h4M8 18h4"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9"/><path d="M16 3.1a4 4 0 0 1 0 7.8"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8M8 17h5"/>',
    "directions": '<path d="M3 11 22 2l-9 19-2-8z"/>',
    # Product categories
    "degreaser": '<path d="M12 2.7S6 9.3 6 14a6 6 0 0 0 12 0c0-4.7-6-11.3-6-11.3z"/><path d="M4 4l16 16"/>',
    "detergent": '<path d="M9 2h4M10.5 2v3"/><path d="M8 5h6l1 3v12a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V8z"/><path d="M7 12h8"/><circle cx="19" cy="5" r="1.6"/><circle cx="20" cy="10" r="1"/>',
    "bleach": '<path d="M12 2.7S5.5 9.7 5.5 14.7a6.5 6.5 0 0 0 13 0c0-5-6.5-12-6.5-12z"/><path d="M12 12v6M9 15h6"/>',
    "freshener": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.1-6 2.4-.5 4.9-2 5.9-4"/>',
    "toilet": '<path d="M7 2h6v8H7z"/><path d="M4 10h16a6 6 0 0 1-6 6h-4a6 6 0 0 1-6-6z"/><path d="m9 16-1 6h8l-1-6"/>',
    "handsoap": '<path d="M10 2h5M12.5 2v4"/><path d="M9.5 6h6v3"/><path d="M7 9h10a1 1 0 0 1 1 1v10a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V10a1 1 0 0 1 1-1z"/><path d="M9 15h6"/>',
    "bodycare": '<path d="M13 2.5s-2.5 2.7-2.5 4.4a2.5 2.5 0 0 0 5 0c0-1.7-2.5-4.4-2.5-4.4z"/><path d="M3 12h3.5l3.2 2H14a1.5 1.5 0 0 1 0 3h-4"/><path d="M6.5 20H15l5.5-4.5a1.6 1.6 0 0 0-2-2.5L15 15.5"/><path d="M3 11v10"/>',
    "glass": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M12 3v18M3 12h18"/><path d="m6 9 3-3M14.5 17.5l3-3"/>',
    "floor": '<path d="M2 21h20"/><path d="m4 21 3-8h10l3 8"/><path d="m9.7 13-.9 8M14.3 13l.9 8M5.6 17h12.8"/><path d="M18 3v4M16 5h4"/>',
    "sanitizer": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "stripper": '<path d="m3 17 9 4 9-4"/><path d="m3 12 9 4 9-4"/><path d="M12 3 3 7l9 4 2.5-1.1"/><path d="m12 3 9 4-4 1.8"/>',
    "dishwash": '<circle cx="12" cy="14" r="7"/><circle cx="12" cy="14" r="3"/><path d="M12 2v2M7 3.5l1 1.7M17 3.5l-1 1.7"/>',
    "steel": '<path d="M4 11h16v5a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z"/><path d="M2 11h2M20 11h2"/><path d="M9 11V9.5a3 3 0 0 1 6 0V11"/><path d="M19 2v3M17.5 3.5h3"/>',
    "car": '<path d="M5 17H3v-5l2-5h14l2 5v5h-2"/><path d="M3 12h18M9 17h6"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
    "rig": '<path d="M6 22 12 3l6 19"/><path d="M9 12.5h6M7.7 17h8.6"/><path d="M2 22h20"/><path d="M12 3V1.5"/>',
    # Sectors
    "factory": '<path d="M2 20V9l6 4V9l6 4V5h4l2 15z"/><path d="M2 20h20"/><path d="M7 17h2M12 17h2M17 17h1"/>',
    "fuel": '<path d="M3 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18"/><path d="M2 22h14"/><path d="M15 9h2a2 2 0 0 1 2 2v6a1.5 1.5 0 0 0 3 0V8l-3-3"/><path d="M6 7h6v4H6z"/>',
    "bucket": '<path d="M5 10h14l-1.6 11a1 1 0 0 1-1 .9H7.6a1 1 0 0 1-1-.9z"/><path d="M8 10a4 4 0 0 1 8 0"/><path d="m17 2-4 13"/>',
    "cloche": '<path d="M3 18h18"/><path d="M5 18a7 7 0 0 1 14 0"/><path d="M12 9V7M10 7h4"/><path d="M2 21h20"/>',
    "bed": '<path d="M2 4v16"/><path d="M2 8h18a2 2 0 0 1 2 2v10"/><path d="M2 17h20"/><path d="M6 8v9"/>',
    "sign": '<rect x="3" y="3" width="18" height="12" rx="1"/><path d="M7 15v7M17 15v7"/><path d="M7 8h10M7 11h6"/>',
}
CAT_ICON = {
    "degreaser": "degreaser", "detergent": "detergent", "bleach": "bleach", "freshener": "freshener",
    "toilet-maintenance": "toilet", "hand-soap": "handsoap", "body-care": "bodycare", "glass-cleaner": "glass",
    "floor-specialist": "floor", "food-sanitizer": "sanitizer", "stripper": "stripper", "auto-dishwash": "dishwash",
    "stainless-steel-cleaner": "steel", "car-care": "car", "oil-and-gas": "rig",
}
SECTOR_ICON = {
    "food-factories": "factory", "petrol-stations": "fuel", "janitor-cleaning": "bucket", "commercial-building": "building",
    "food-chains-restaurants": "cloche", "hotel-resort": "bed", "canopy-signboard": "sign", "oil-gas-rigwash": "rig",
}

def icon(name, cls=""):
    c = ("bz-icon " + cls).strip()
    return f'<svg class="{c}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'

def sprite():
    syms = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">{syms}</svg>'

WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.2c0-.1-.2-.2-.4-.3z"/></svg>'

# --------------------------------------------------------------------------
# Shared parts
# --------------------------------------------------------------------------
NAV = [  # key, label, url
    ("home", "Home", "index.html"),
    ("about", "About Us", "about-us.html"),
    ("products", "Our Product", "products.html"),
    ("company", "Our Company", "our-company.html"),
    ("partners", "Our Business Partners", "business-partners.html"),
    ("contact", "Contact Us", "contact-us.html"),
]
FOOTER_LINKS = [(m["label"], m["url"]) for m in SITE["main_menu"]]

def cur(a, b):
    return ' aria-current="page"' if a == b else ""

def header(p, active, cat_slug=None):
    t = f'''
<div class="bz-topbar">
  <div class="bz-container bz-topbar__inner">
    <div class="bz-topbar__group">
      <a href="{C["phone_link"]}">{icon("phone")}{e(C["phone_display"])}</a>
      <span>{icon("fax")}Fax: {e(C["fax_display"])}</span>
      <a href="{C["email_link"]}">{icon("mail")}{e(C["email"])}</a>
    </div>
    <div class="bz-topbar__group">
      <a href="{p}contact-us.html">{icon("pin")}Batu Caves, Selangor, Malaysia</a>
    </div>
  </div>
</div>'''
    mega_links = "".join(
        f'<a class="bz-mega__link" href="{p}{c["url"]}"{cur(cat_slug, c["slug"])}>{icon(CAT_ICON[c["slug"]])}{e(c["name"])}</a>'
        for c in CATS)
    items = []
    for key, label, url in NAV:
        if key == "products":
            cls = " is-current" if active == "products" else ""
            items.append(f'''<li class="bz-nav__item bz-nav__item--mega{cls}">
          <a class="bz-nav__link" href="{p}{url}"{cur(active, "products") if not cat_slug else ""}>{label}</a>
          <button class="bz-nav__link bz-nav__toggle" type="button" aria-expanded="false" aria-controls="bz-mega"><span class="bz-sr">Show product categories</span>{icon("chevron")}</button>
          <div class="bz-mega" id="bz-mega">
            <div class="bz-container bz-mega__inner">
              <div class="bz-mega__grid">{mega_links}</div>
              <div class="bz-mega__foot"><span>Product Categories</span><a class="bz-textlink" href="{p}products.html">View all products {icon("arrow")}</a></div>
            </div>
          </div>
        </li>''')
        else:
            items.append(f'<li class="bz-nav__item"><a class="bz-nav__link" href="{p}{url}"{cur(active, key)}>{label}</a></li>')
    drawer_items = []
    for key, label, url in NAV[:5] + [("enquiry", "Online Enquiry", "online-enquiry.html"), NAV[5]]:
        if key == "products":
            sub = "".join(f'<a href="{p}{c["url"]}"{cur(cat_slug, c["slug"])}>{icon(CAT_ICON[c["slug"]])}{e(c["name"])}</a>' for c in CATS)
            drawer_items.append(f'''<li><details class="bz-drawer__acc"{" open" if active == "products" else ""}>
          <summary>Our Product {icon("chevron")}</summary>
          <div class="bz-drawer__sub"><a href="{p}products.html"{cur(active if not cat_slug else "", "products")}>{icon("grid")}View All Products</a>{sub}</div>
        </details></li>''')
        else:
            drawer_items.append(f'<li><a href="{p}{url}"{cur(active, key)}>{label}</a></li>')
    return t + f'''
<header class="bz-header">
  <div class="bz-container bz-header__inner">
    <a class="bz-logo" href="{p}index.html" data-img-box="is-fallback" aria-label="BZ Chemical Industries (M) Sdn Bhd, home">
      <img src="{p}assets/images/brand/logo.png" width="750" height="126" alt="BZ Chemical Industries (M) Sdn Bhd">
      <span class="bz-logo__text" aria-hidden="true">BZ Chemical<span>INDUSTRIES (M) SDN BHD</span></span>
    </a>
    <nav class="bz-nav" aria-label="Main">
      <ul class="bz-nav__list">
        {"".join(items)}
      </ul>
    </nav>
    <div class="bz-header__actions">
      <a class="bz-btn bz-btn--accent bz-header__cta" href="{p}online-enquiry.html">Online Enquiry</a>
      <button class="bz-burger" type="button" aria-expanded="false" aria-controls="bz-drawer"><span class="bz-sr">Open menu</span>{icon("menu")}</button>
    </div>
  </div>
</header>
<div class="bz-drawer" id="bz-drawer" aria-hidden="true">
  <div class="bz-drawer__overlay" data-drawer-close></div>
  <div class="bz-drawer__panel" role="dialog" aria-modal="true" aria-label="Menu">
    <div class="bz-drawer__head"><strong>Menu</strong><button class="bz-drawer__close" type="button" data-drawer-close><span class="bz-sr">Close menu</span>{icon("close")}</button></div>
    <ul class="bz-drawer__list">
      {"".join(drawer_items)}
    </ul>
    <div class="bz-drawer__contact">
      <a href="{C["phone_link"]}">{icon("phone")}{e(C["phone_display"])}</a>
      <a href="{C["email_link"]}">{icon("mail")}{e(C["email"])}</a>
      <span>{icon("pin")}{e(C["address_single_line"])}</span>
      <a class="bz-btn bz-btn--accent bz-btn--block" href="{p}online-enquiry.html">Online Enquiry</a>
    </div>
  </div>
</div>'''

def cta_band(p):
    return f'''
<section class="bz-cta" aria-label="Enquiry">
  <div class="bz-container">
    <div class="bz-cta__box">
      <div>
        <h2>Need a quotation or product specification?</h2>
        <p>{e(PAGES["online_enquiry"]["intro"].split(".")[0])}.</p>
      </div>
      <div class="bz-btn-row">
        <a class="bz-btn bz-btn--accent" href="{p}online-enquiry.html?type=quotation">Request Quotation {icon("arrow", "bz-icon--arrow")}</a>
        <a class="bz-btn bz-btn--outline-light" href="{C["phone_link"]}">{icon("phone")}Call {e(C["phone_display"])}</a>
      </div>
    </div>
  </div>
</section>'''

def footer(p, plain=False):
    q = "".join(f'<li><a href="{p}{u}">{e(l)}</a></li>' for l, u in FOOTER_LINKS)
    cats = "".join(f'<li><a href="{p}{c["url"]}">{e(c["name"])}</a></li>' for c in CATS)
    addr = "<br>".join(e(x) for x in C["address_lines"])
    f = SITE["footer"]
    return f'''
<footer class="bz-footer{" bz-footer--plain" if plain else ""}">
  <div class="bz-container bz-footer__grid">
    <div>
      <a class="bz-footer__logo" href="{p}index.html" data-img-box="is-fallback" aria-label="BZ Chemical home">
        <img src="{p}assets/images/brand/logo-footer.gif" width="150" height="70" alt="BZ Chemical">
        <span class="bz-logo__text" aria-hidden="true">BZ Chemical<span>INDUSTRIES (M) SDN BHD</span></span>
      </a>
      <p class="bz-footer__legal">{e(C["legal_name"])}</p>
      <p class="bz-footer__about">{e(SITE["seo"]["meta_description"].replace("BZ Chemical - ", ""))}</p>
    </div>
    <nav aria-label="Quick links">
      <h2>Quick Links</h2>
      <ul class="bz-footer__links">{q}</ul>
    </nav>
    <nav aria-label="Product categories">
      <h2>Our Product</h2>
      <ul class="bz-footer__links bz-footer__links--cols">{cats}</ul>
    </nav>
    <div>
      <h2>Contact Us</h2>
      <address class="bz-footer__contact" style="font-style:normal">
        <span>{icon("pin")}<span>{addr}</span></span>
        <a href="{C["phone_link"]}">{icon("phone")}Tel : {e(C["phone_display"])}</a>
        <span>{icon("fax")}Fax : {e(C["fax_display"])}</span>
        <a href="{C["email_link"]}">{icon("mail")}E-Mail : {e(C["email"])}</a>
        <a href="{e(SITE["map"]["directions_url"])}" target="_blank" rel="noopener">{icon("directions")}Get Directions</a>
      </address>
    </div>
  </div>
  <div class="bz-footer__bottom">
    <div class="bz-container">
      <p>Copyright &copy; <span data-year>2026</span> BZ Chemical. All Rights Reserved.</p>
      <p><a href="{e(f["credit_url"])}" target="_blank" rel="noopener">{e(f["credit_text"])}</a></p>
    </div>
  </div>
</footer>
<button class="bz-totop" type="button"><span class="bz-sr">Back to top</span>{icon("arrow-up")}</button>
<a class="bz-wa" href="#" target="_blank" rel="noopener">{WA_SVG}<span>WhatsApp</span></a>'''

def org_jsonld():
    data = {
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "name": C["legal_name"], "alternateName": C["short_name"], "url": BASE_URL,
        "logo": BASE_URL + "assets/images/brand/logo.png", "image": BASE_URL + "assets/images/hero/home-hero.jpg",
        "description": SITE["seo"]["meta_description"],
        "telephone": "+60361888477", "faxNumber": "+60361841559", "email": C["email"], "foundingDate": "1996-12",
        "address": {"@type": "PostalAddress", "streetAddress": "No. 41A, Jalan SG3/12, Pusat Bandar Sri Gombak",
                    "postalCode": "68100", "addressLocality": "Batu Caves", "addressRegion": "Selangor Darul Ehsan",
                    "addressCountry": "MY"},
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'

def page(path, title, description, body, active, *, depth=0, cat_slug=None, cta=True, plain_footer=False,
         noindex=False, extra_head="", keywords=None):
    p = "../" * depth
    canonical = BASE_URL + ("" if path == "index.html" else path)
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ""
    kw = f'<meta name="keywords" content="{e(keywords)}">' if keywords else ""
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
{kw}{robots}
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BZ Chemical">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE_URL}assets/images/hero/home-hero.jpg">
<meta name="theme-color" content="#0A2342">
<link rel="icon" href="{p}assets/images/brand/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{p}assets/images/brand/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{p}assets/images/brand/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap">
<link rel="stylesheet" href="{p}assets/css/style.css">
{extra_head}
</head>
<body>
<a class="bz-skip" href="#main">Skip to content</a>
{sprite()}
{header(p, active, cat_slug)}
<main id="main">
{body}
{cta_band(p) if cta else ""}
</main>
{footer(p, plain=plain_footer or not cta)}
<script src="{p}assets/js/main.js" defer></script>
</body>
</html>
'''
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    return path

def banner(p, title, crumbs, image, sub=None, img_alt=""):
    items = [f'<li><a href="{p}index.html">Home</a></li>']
    for label, url in crumbs:
        items.append(f'<li><a href="{p}{url}">{e(label)}</a></li>' if url else f'<li><span aria-current="page">{e(label)}</span></li>')
    s = f'<p class="bz-banner__sub">{e(sub)}</p>' if sub else ""
    return f'''
<section class="bz-banner">
  <div class="bz-banner__bg" data-img-box><img src="{p}{image}" width="1600" height="500" alt="{e(img_alt)}" fetchpriority="high"></div>
  <div class="bz-container bz-banner__inner">
    <nav class="bz-breadcrumb" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>
    <h1>{e(title)}</h1>{s}
  </div>
</section>'''

def count_label(n):
    return f"{n} product" + ("" if n == 1 else "s")

def enquiry_url(p, typ, product=None):
    q = {"type": typ}
    if product:
        q["product"] = product
    return f"{p}online-enquiry.html?" + urllib.parse.urlencode(q)

def cat_cards(p):
    return "".join(f'''
      <a class="bz-cat bz-reveal" href="{p}{c["url"]}">
        <span class="bz-icon-tile">{icon(CAT_ICON[c["slug"]], "bz-icon--lg")}</span>
        <span class="bz-cat__name">{e(c["name"])}</span>
        <span class="bz-cat__foot"><span>{count_label(len(c["products"]))}</span>{icon("arrow")}</span>
      </a>''' for c in CATS)

# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
built = []

def build_home():
    p = ""
    h = PAGES["home"]
    ab = PAGES["about_us"]
    tob = ab["type_of_business"]["text"].replace(" ,", ", ").replace("  ", " ")
    quick_icons = {"Our Company": "building", "Our Product": "grid", "Our Business Partners": "users", "Online Enquiry": "message"}
    quick = "".join(f'''
      <a class="bz-quick__card bz-reveal" href="{p}{q["url"]}">
        <span class="bz-quick__media" data-img-box>{icon(quick_icons[q["label"]])}<img src="{p}{q["image"]}" width="600" height="375" alt="" loading="lazy"></span>
        <span class="bz-quick__body"><h3>{e(q["label"])}</h3>{icon("arrow")}</span>
      </a>''' for q in SITE["quick_links"])
    sectors = "".join(f'''
      <a class="bz-sector-tile bz-reveal" href="{p}business-partners.html#{s["anchor"]}">{icon(SECTOR_ICON[s["anchor"]], "bz-icon--lg")}<span>{e(s["index_label"])}</span></a>'''
        for s in PARTNERS["sectors"])
    suppliers = "".join(f'<span class="bz-chip bz-chip--light">{e(n)}</span>' for n in ab["quality"]["supplier_names_as_written"])
    body = f'''
<section class="bz-hero">
  <div class="bz-hero__bg" data-img-box>
    <!-- To add more slideshow images, copy this div, change the file name and remove "is-active". -->
    <div class="bz-hero__slide is-active"><img src="assets/images/hero/home-hero.jpg" width="1920" height="900" alt="" fetchpriority="high"></div>
  </div>
  <div class="bz-container">
    <div class="bz-hero__content">
      <p class="bz-eyebrow">{e(C["legal_name"])}</p>
      <h1>Industrial, Maintenance and <em>Hygiene Cleaning Chemicals</em></h1>
      <p class="bz-hero__lead">{e(tob)}</p>
      <div class="bz-btn-row">
        <a class="bz-btn bz-btn--accent" href="products.html">Explore Our Products {icon("arrow", "bz-icon--arrow")}</a>
        <a class="bz-btn bz-btn--outline-light" href="online-enquiry.html?type=quotation">Request Quotation</a>
      </div>
    </div>
  </div>
  <span class="bz-scrollcue" aria-hidden="true"></span>
</section>

<section class="bz-facts" aria-label="Key facts">
  <div class="bz-container">
    <div class="bz-facts__grid">
      <div class="bz-fact">{icon("calendar")}<strong>Since 1996</strong><span>Founded December 1996</span></div>
      <div class="bz-fact">{icon("layers")}<strong>{len(CATS)}</strong><span>Product categories</span></div>
      <div class="bz-fact">{icon("fuel")}<strong>300+</strong><span>Petrol stations supplied</span></div>
      <div class="bz-fact">{icon("award")}<strong>British Standard</strong><span>Internationally formulated</span></div>
    </div>
  </div>
</section>

<section class="bz-section">
  <div class="bz-container bz-split">
    <div class="bz-reveal">
      <p class="bz-eyebrow">About BZ Chemical</p>
      <h2>{e(h["heading"])}</h2>
      <div class="bz-prose bz-mt-24">
        <p>{h["paragraphs"][0]}</p>
        <div class="bz-highlight">
          <strong>Customized Chemical Program</strong>
          <p>&ldquo;&hellip;give us the unique ability to custom blend chemicals to meet our customers requirement&hellip;&rdquo;</p>
        </div>
        <p>{h["paragraphs"][1]}</p>
      </div>
      <div class="bz-btn-row bz-mt-32">
        <a class="bz-btn bz-btn--primary" href="about-us.html">Read More About Us {icon("arrow", "bz-icon--arrow")}</a>
      </div>
    </div>
    <div class="bz-frame bz-reveal">
      <div class="bz-frame__img" data-img-box><img src="assets/images/pages/our-company.jpg" width="800" height="600" alt="BZ Chemical Industries" loading="lazy"></div>
    </div>
  </div>
</section>

<section class="bz-section bz-section--tight">
  <div class="bz-container">
    <div class="bz-quick">{quick}
    </div>
  </div>
</section>

<section class="bz-section bz-section--surface">
  <div class="bz-container">
    <div class="bz-section-head__row">
      <div class="bz-section-head">
        <p class="bz-eyebrow">Our Product</p>
        <h2>Product Categories</h2>
        <p>{e(PRODUCTS["intro"])}</p>
      </div>
      <a class="bz-btn bz-btn--outline" href="products.html">View All Products {icon("arrow", "bz-icon--arrow")}</a>
    </div>
    <div class="bz-cats">{cat_cards(p)}
    </div>
  </div>
</section>

<section class="bz-section">
  <div class="bz-container">
    <div class="bz-section-head bz-section-head--center">
      <p class="bz-eyebrow">Our Business Partners</p>
      <h2>Industries We Serve</h2>
      <p>{e(PARTNERS["intro"])}</p>
    </div>
    <div class="bz-sectors">{sectors}
    </div>
  </div>
</section>

<section class="bz-section bz-section--navy bz-hexbg">
  <div class="bz-container bz-split">
    <div class="bz-reveal">
      <p class="bz-eyebrow">Quality</p>
      <h2>Internationally Formulated</h2>
      <p class="bz-mt-24" style="max-width:62ch">{e(ab["quality"]["text"])}</p>
      <div class="bz-btn-row bz-mt-32"><a class="bz-btn bz-btn--outline-light" href="about-us.html">Read More About Us {icon("arrow", "bz-icon--arrow")}</a></div>
    </div>
    <div class="bz-reveal">
      <p class="bz-eyebrow">Raw materials imported from</p>
      <div class="bz-chips bz-supplier-chips">{suppliers}</div>
    </div>
  </div>
</section>
<div class="bz-cta-spacer"></div>'''
    built.append(page("index.html", SITE["seo"]["home_title"], SITE["seo"]["meta_description"], body, "home",
                      keywords=SITE["seo"]["meta_keywords"], extra_head=org_jsonld()))

def build_about():
    p = ""
    a = PAGES["about_us"]
    pts = "".join(f'<li>{icon("check")}<span>{x}</span></li>' for x in a["vision"]["points"])
    sup = "".join(f'<span class="bz-chip bz-chip--tint">{e(n)}</span>' for n in a["quality"]["supplier_names_as_written"])
    sectors = "".join(f'<span class="bz-chip">{e(n)}</span>' for n in a["type_of_business"]["sectors"])
    body = banner(p, "About Us", [("About Us", None)], a["banner_image"]) + f'''
<section class="bz-section">
  <div class="bz-container bz-grid-2">
    <article class="bz-card bz-card--lift bz-reveal">
      <div class="bz-card__label"><span class="bz-icon-tile">{icon("target", "bz-icon--lg")}</span><h2>{e(a["mission"]["label"])}</h2></div>
      <p>{e(a["mission"]["text"])}</p>
    </article>
    <article class="bz-card bz-card--lift bz-reveal">
      <div class="bz-card__label"><span class="bz-icon-tile">{icon("eye", "bz-icon--lg")}</span><h2>{e(a["vision"]["label"])}</h2></div>
      <p>{e(a["vision"]["text"])}</p>
      <ul class="bz-checklist">{pts}</ul>
    </article>
  </div>
</section>

<section class="bz-section bz-section--surface">
  <div class="bz-container bz-split">
    <div class="bz-reveal">
      <p class="bz-eyebrow">{e(a["quality"]["label"])}</p>
      <h2>Internationally Formulated</h2>
      <p class="bz-mt-24" style="max-width:62ch">{e(a["quality"]["text"])}</p>
    </div>
    <div class="bz-card bz-reveal">
      <span class="bz-tag">{icon("award", "bz-icon--sm")}British Standard</span>
      <h3 class="bz-mt-24">Raw materials imported from</h3>
      <div class="bz-chips bz-mt-24">{sup}</div>
    </div>
  </div>
</section>

<section class="bz-section">
  <div class="bz-container">
    <div class="bz-panel bz-reveal">
      <span class="bz-icon-tile bz-icon-tile--navy">{icon("briefcase", "bz-icon--lg")}</span>
      <div>
        <p class="bz-eyebrow">{e(a["type_of_business"]["label"])}</p>
        <p style="font-size:1.12em;color:var(--bz-navy-900);font-weight:500;max-width:70ch">{e(a["type_of_business"]["text"])}</p>
        <div class="bz-chips bz-mt-24">{sectors}</div>
      </div>
    </div>
    <div class="bz-btn-row bz-mt-40">
      <a class="bz-btn bz-btn--primary" href="our-company.html">Our Company {icon("arrow", "bz-icon--arrow")}</a>
      <a class="bz-btn bz-btn--outline" href="products.html">Our Product {icon("arrow", "bz-icon--arrow")}</a>
    </div>
  </div>
</section>
<div class="bz-cta-spacer"></div>'''
    built.append(page("about-us.html", SITE["seo"]["page_titles"]["about-us.html"], a["mission"]["text"][:158], body, "about"))

def build_company():
    p = ""
    c = PAGES["our_company"]
    paras = "".join(f"<p>{x}</p>" for x in c["paragraphs"])
    tl = "".join(f'''
      <div class="bz-timeline__item bz-reveal"><span class="bz-timeline__dot"></span>
        <p class="bz-timeline__date">{e(t["date"])}</p><p>{e(t["text"])}</p></div>''' for t in c["timeline"])
    body = banner(p, "Our Company", [("Our Company", None)], c["banner_image"]) + f'''
<section class="bz-section">
  <div class="bz-container bz-split">
    <div class="bz-prose bz-reveal">
      <p class="bz-eyebrow">Our Company</p>
      {paras}
    </div>
    <div class="bz-frame bz-reveal">
      <div class="bz-frame__img" data-img-box><img src="assets/images/pages/our-company.jpg" width="800" height="600" alt="BZ Chemical Industries" loading="lazy"></div>
    </div>
  </div>
</section>
<section class="bz-section bz-section--surface">
  <div class="bz-container">
    <div class="bz-section-head">
      <p class="bz-eyebrow">Our Company</p>
      <h2>Milestones</h2>
    </div>
    <div class="bz-timeline">{tl}
    </div>
  </div>
</section>
<div class="bz-cta-spacer"></div>'''
    desc = c["paragraphs"][0].replace("<strong>", "").replace("</strong>", "")[:158]
    built.append(page("our-company.html", SITE["seo"]["page_titles"]["our-company.html"], desc, body, "company"))

def build_products_index():
    p = ""
    cards = []
    for c in CATS:
        names = [x["name"] for x in c["products"]]
        chips = "".join(f'<span class="bz-chip bz-chip--small bz-chip--tint">{e(n)}</span>' for n in names[:4])
        if len(names) > 4:
            chips += f'<span class="bz-chip bz-chip--small">+{len(names) - 4} more</span>'
        search = e((c["name"] + " " + " ".join(names)).lower())
        cards.append(f'''
      <article class="bz-card bz-card--lift bz-catcard bz-reveal" data-search="{search}">
        <div class="bz-catcard__head">
          <span class="bz-icon-tile">{icon(CAT_ICON[c["slug"]], "bz-icon--lg")}</span>
          <div><h2><a href="{p}{c["url"]}" style="text-decoration:none">{e(c["name"])}</a></h2><p>{count_label(len(names))}</p></div>
        </div>
        <div class="bz-chips">{chips}</div>
        <a class="bz-textlink" href="{p}{c["url"]}">View Details {icon("arrow")}<span class="bz-sr"> {e(c["name"])}</span></a>
      </article>''')
    body = banner(p, "Our Product", [("Our Product", None)], "assets/images/pages/products.jpg") + f'''
<section class="bz-section">
  <div class="bz-container">
    <div class="bz-section-head">
      <p class="bz-eyebrow">Product Categories</p>
      <p style="font-size:1.15em;color:var(--bz-navy-900);font-weight:500;margin-top:0">{e(PRODUCTS["intro"])}</p>
    </div>
    <div class="bz-search">
      <label class="bz-sr" for="bz-product-search">Search products</label>
      {icon("search")}
      <input id="bz-product-search" type="search" placeholder="Search products…" autocomplete="off">
    </div>
    <div class="bz-catcards">{"".join(cards)}
    </div>
    <p class="bz-empty" id="bz-search-empty" role="status">No products found</p>
  </div>
</section>
<div class="bz-cta-spacer"></div>'''
    built.append(page("products.html", SITE["seo"]["page_titles"]["products.html"],
                      "BZ Chemical products: " + ", ".join(c["name"] for c in CATS) + ".", body, "products"))

def build_category(i, c):
    p = "../"
    prods = c["products"]
    side = "".join(f'<a class="bz-sidebar__link" href="{p}{x["url"]}"{cur(c["slug"], x["slug"])}>{icon(CAT_ICON[x["slug"]])}{e(x["name"])}</a>' for x in CATS)
    scroll = "".join(f'<a class="bz-chip" href="{p}{x["url"]}"{cur(c["slug"], x["slug"])}>{e(x["name"])}</a>' for x in CATS)
    jump = "".join(f'<a class="bz-chip" href="#{x["slug"]}">{e(x["name"])}</a>' for x in prods)
    cards = []
    for n, x in enumerate(prods, 1):
        if x.get("description"):
            desc = f'<p class="bz-product__desc">{e(x["description"])}</p>'
        else:
            desc = ""
        table = ""
        if x.get("table"):
            hd = x["table"]["headers"]
            rows = "".join(f'<div class="bz-feature"><dt>{icon("check")}{e(r["feature"])}</dt><dd>{e(r["benefit"])}</dd></div>' for r in x["table"]["rows"])
            table = f'<dl class="bz-features"><div class="bz-features__head" aria-hidden="true"><span>{e(hd[0])}</span><span>{e(hd[1])}</span></div>{rows}</dl>'
        actions = ""
        if x.get("description"):
            actions += f'<a class="bz-btn bz-btn--accent bz-btn--sm" href="{enquiry_url(p, "quotation", x["name"])}">Request Quotation {icon("arrow", "bz-icon--arrow")}</a>'
        actions += f'<a class="bz-btn bz-btn--outline bz-btn--sm" href="{enquiry_url(p, "specification", x["name"])}">{icon("file")}Request Specification</a>'
        cards.append(f'''
        <article class="bz-card bz-product bz-reveal" id="{x["slug"]}">
          <div class="bz-product__head"><span class="bz-product__num">{n:02d}</span><h2>{e(x["name"])}</h2></div>
          {desc}{table}
          <div class="bz-product__actions">{actions}</div>
        </article>''')
    prev_c = CATS[i - 1] if i > 0 else None
    next_c = CATS[i + 1] if i < len(CATS) - 1 else None
    pager = '<nav class="bz-pager" aria-label="Product categories">'
    pager += (f'<a href="{p}{prev_c["url"]}"><span>{icon("arrow-left")}Previous category</span><strong>{e(prev_c["name"])}</strong></a>' if prev_c else "<span></span>")
    pager += (f'<a class="bz-pager__next" href="{p}{next_c["url"]}"><span>Next category{icon("arrow")}</span><strong>{e(next_c["name"])}</strong></a>' if next_c else "")
    pager += "</nav>"
    body = banner(p, c["name"], [("Our Product", "products.html"), (c["name"], None)], "assets/images/pages/products.jpg",
                  sub=count_label(len(prods))) + f'''
<div class="bz-container"><nav class="bz-catscroll" aria-label="Product categories">{scroll}</nav></div>
<section class="bz-section" style="padding-top:48px">
  <div class="bz-container bz-layout">
    <aside class="bz-sidebar" aria-label="Product categories">
      <div class="bz-sidebar__box"><p class="bz-sidebar__title">Product Categories</p>{side}</div>
      <div class="bz-sidebar__help">
        <strong>Online Enquiry</strong>
        <p>{e(PAGES["online_enquiry"]["intro"].split(".")[0])}.</p>
        <p class="bz-mt-24"><a href="{C["phone_link"]}">{e(C["phone_display"])}</a><br><a href="{C["email_link"]}">{e(C["email"])}</a></p>
      </div>
    </aside>
    <div>
      <nav class="bz-jump" aria-label="Products on this page"><div class="bz-chips">{jump}</div></nav>
      <div class="bz-products">{"".join(cards)}
      </div>
      {pager}
    </div>
  </div>
</section>
<div class="bz-cta-spacer"></div>'''
    title = SITE["seo"]["page_titles"]["category_pattern"].replace("{Category}", c["name"])
    desc = f'{c["name"]} products from BZ Chemical: ' + ", ".join(x["name"].title() for x in prods) + "."
    built.append(page(f'products/{c["slug"]}.html', title, desc[:300], body, "products", depth=1, cat_slug=c["slug"]))

def build_partners():
    p = ""
    chips = "".join(f'<a class="bz-chip" href="#{s["anchor"]}">{e(s["index_label"])}</a>' for s in PARTNERS["sectors"])
    secs = "".join(f'''
<section class="bz-sector" id="{s["anchor"]}" aria-labelledby="h-{s["anchor"]}">
  <span class="bz-anchor" id="{s["old_anchor"]}"></span>
  <div class="bz-container bz-sector__grid bz-reveal">
    <div class="bz-sector__icon">{icon(SECTOR_ICON[s["anchor"]], "bz-icon--xl")}<b>{s["old_anchor"]}</b></div>
    <div class="bz-prose">
      <h2 id="h-{s["anchor"]}">{e(s["title"])}</h2>
      {"".join(f"<p>{e(x)}</p>" for x in s["paragraphs"])}
    </div>
  </div>
</section>''' for s in PARTNERS["sectors"])
    body = banner(p, "Our Business Partners", [("Our Business Partners", None)], PARTNERS["banner_image"]) + f'''
<div class="bz-index">
  <div class="bz-container">
    <p class="bz-jump__label">{e(PARTNERS["intro"])}</p>
    <nav aria-label="Business partner categories"><div class="bz-chips">{chips}</div></nav>
  </div>
</div>
{secs}
<div class="bz-container bz-center" style="padding:24px 0 40px"><a class="bz-textlink" href="#main">{icon("arrow-up")}Back to top</a></div>
<div class="bz-cta-spacer"></div>'''
    built.append(page("business-partners.html", SITE["seo"]["page_titles"]["business-partners.html"],
                      "BZ Chemical business partners: " + ", ".join(s["index_label"] for s in PARTNERS["sectors"]) + ".", body, "partners"))

def contact_rows():
    return f'''
        <div class="bz-contact-row"><span class="bz-icon-tile">{icon("phone")}</span><div><small>Tel</small><a href="{C["phone_link"]}">{e(C["phone_display"])}</a></div></div>
        <div class="bz-contact-row"><span class="bz-icon-tile">{icon("fax")}</span><div><small>Fax</small><span>{e(C["fax_display"])}</span></div></div>
        <div class="bz-contact-row"><span class="bz-icon-tile">{icon("mail")}</span><div><small>E-Mail</small><a href="{C["email_link"]}">{e(C["email"])}</a></div></div>'''

def build_enquiry():
    p = ""
    q = PAGES["online_enquiry"]
    f = {x["name"]: x for x in q["fields"]}
    def field(name, typ, auto, half=False):
        x = f[name]
        req = ' required aria-required="true"' if x["required"] else ""
        star = '<span class="bz-req" aria-hidden="true">*</span>' if x["required"] else ""
        err = "Please enter a valid e-mail address." if typ == "email" else "This field is required."
        if typ == "textarea":
            ctrl = f'<textarea id="f-{name}" name="{name}" rows="6"{req} aria-describedby="e-{name}" maxlength="5000"></textarea>'
        else:
            ctrl = f'<input id="f-{name}" name="{name}" type="{typ}" autocomplete="{auto}"{req} aria-describedby="e-{name}" maxlength="200">'
        return f'<div class="bz-field"><label for="f-{name}">{e(x["label"])}{star}</label>{ctrl}<p class="bz-error" id="e-{name}">{err}</p></div>'
    checks = "".join(f'<label class="bz-check"><input type="checkbox" name="type[]" value="{e(o)}">{e(o)}</label>' for o in f["type[]"]["options"])
    body = banner(p, "Online Enquiry", [("Online Enquiry", None)], q["image"]) + f'''
<section class="bz-section">
  <div class="bz-container bz-form-layout">
    <div class="bz-card bz-reveal">
      <p class="bz-eyebrow">Online Enquiry</p>
      <p style="font-size:1.08em;color:var(--bz-navy-900);margin-bottom:28px">{e(q["intro"])}</p>
      <div class="bz-alert bz-alert--error" id="bz-form-alert" role="alert" hidden>Sorry, your enquiry could not be sent. Please check the form and try again, or e-mail us at {e(C["email"])}.</div>
      <form class="bz-form" id="bz-enquiry-form" action="send-enquiry.php" method="post" novalidate>
        <div class="bz-form__row">{field("name", "text", "name")}{field("email", "email", "email")}</div>
        <div class="bz-form__row">{field("phone", "tel", "tel")}<div></div></div>
        <fieldset class="bz-fieldset"><legend>{e(f["type[]"]["label"])}</legend><div class="bz-checks">{checks}</div></fieldset>
        {field("subject", "text", "off")}
        {field("message", "textarea", "off")}
        <label class="bz-check bz-check--plain"><input type="checkbox" name="copy" value="1">{e(f["copy"]["label"])}</label>
        <div class="bz-hp" aria-hidden="true"><label for="f-website">Website</label><input id="f-website" type="text" name="website" tabindex="-1" autocomplete="off"></div>
        <input type="hidden" name="ts" value="">
        <div><button class="bz-btn bz-btn--accent" type="submit">{e(q["submit_label"])} {icon("send")}</button></div>
      </form>
    </div>
    <aside class="bz-aside bz-reveal">
      <div class="bz-aside__img" data-img-box><img src="{p}{q["image"]}" width="800" height="500" alt="" loading="lazy"></div>
      <div class="bz-contact-card">
        <h2>{e(C["legal_name"])}</h2>
        <div class="bz-contact-list">{contact_rows()}
          <div class="bz-contact-row"><span class="bz-icon-tile">{icon("pin")}</span><div><small>Address</small><span>{e(C["address_single_line"])}</span></div></div>
        </div>
        <div class="bz-btn-row"><a class="bz-btn bz-btn--outline-light bz-btn--sm" href="contact-us.html">{icon("pin")}View on Map</a></div>
      </div>
    </aside>
  </div>
</section>'''
    built.append(page("online-enquiry.html", SITE["seo"]["page_titles"]["online-enquiry.html"], q["intro"], body, "enquiry", cta=False))

def build_contact():
    p = ""
    addr = "<br>".join(e(x) for x in C["address_lines"])
    body = banner(p, "Contact Us", [("Contact Us", None)], "assets/images/pages/contact-box.jpg") + f'''
<section class="bz-section">
  <div class="bz-container bz-contact-layout">
    <div class="bz-contact-card bz-reveal">
      <p class="bz-eyebrow">Contact Us</p>
      <h2 style="font-size:22px">{e(C["legal_name"])}</h2>
      <div class="bz-contact-list">
        <div class="bz-contact-row"><span class="bz-icon-tile">{icon("pin")}</span><div><small>Address</small><span>{addr}</span></div></div>
        {contact_rows()}
      </div>
      <div class="bz-btn-row">
        <a class="bz-btn bz-btn--accent" href="{e(SITE["map"]["directions_url"])}" target="_blank" rel="noopener">{icon("directions")}Get Directions</a>
        <a class="bz-btn bz-btn--outline-light" href="online-enquiry.html">Online Enquiry</a>
      </div>
    </div>
    <div class="bz-map bz-reveal">
      <iframe src="{e(SITE["map"]["embed_src"])}" title="BZ Chemical location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
    </div>
  </div>
</section>
<div class="bz-cta-spacer"></div>'''
    built.append(page("contact-us.html", SITE["seo"]["page_titles"]["contact-us.html"],
                      f'{C["legal_name"]}, {C["address_single_line"]}. Tel {C["phone_display"]}, E-mail {C["email"]}.', body, "contact",
                      extra_head=org_jsonld()))

def build_thanks():
    t = PAGES["thank_you"]
    body = f'''
<section class="bz-section">
  <div class="bz-container bz-center-page">
    <span class="bz-icon-tile" style="background:rgba(30,158,98,.12);color:var(--bz-green-600)">{icon("check", "bz-icon--xl")}</span>
    <h1>{e(t["heading"])}</h1>
    <p>{e(t["text"])}</p>
    <div class="bz-btn-row">
      <a class="bz-btn bz-btn--primary" href="index.html">Back to Home</a>
      <a class="bz-btn bz-btn--outline" href="products.html">Our Product</a>
    </div>
  </div>
</section>'''
    built.append(page("thank-you.html", "Thank You | BZ Chemical", t["text"], body, "enquiry", cta=False, noindex=True))

def build_404():
    # Absolute paths so the page also works when served for a missing URL deep in the site.
    links = "".join(f'<a class="bz-chip" href="/{u}">{e(l)}</a>' for l, u in FOOTER_LINKS)
    body = f'''
<section class="bz-section">
  <div class="bz-container bz-center-page">
    <span class="bz-icon-tile">{icon("search", "bz-icon--xl")}</span>
    <h1>{e(PAGES["not_found"]["heading"])}</h1>
    <div class="bz-chips bz-mt-32" style="justify-content:center">{links}</div>
  </div>
</section>
<section class="bz-section bz-section--surface">
  <div class="bz-container">
    <div class="bz-section-head bz-section-head--center"><p class="bz-eyebrow">Our Product</p><h2>Product Categories</h2></div>
    <div class="bz-cats">{cat_cards("/")}</div>
  </div>
</section>'''
    path = page("404.html", "Page Not Found | BZ Chemical", "Page not found.", body, "", cta=False, noindex=True)
    # make asset links absolute in the 404 page
    fp = os.path.join(ROOT, path)
    s = open(fp, encoding="utf-8").read()
    for a in ('href="assets/', 'src="assets/'):
        s = s.replace(a, a.replace('"', '"/'))
    for l, u in FOOTER_LINKS + [("", "index.html"), ("", "products.html"), ("", "contact-us.html"), ("", "online-enquiry.html")]:
        s = s.replace(f'href="{u}', f'href="/{u}')
    s = s.replace('href="products/', 'href="/products/').replace('href="//', 'href="/')
    open(fp, "w", encoding="utf-8").write(s)
    built.append(path)

def build_sitemap():
    today = datetime.date.today().isoformat()
    urls = [x for x in built if x not in ("404.html", "thank-you.html")]
    items = "".join(f"  <url><loc>{BASE_URL}{'' if u == 'index.html' else u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}</urlset>\n')

if __name__ == "__main__":
    build_home(); build_about(); build_company(); build_products_index()
    for i, c in enumerate(CATS):
        build_category(i, c)
    build_partners(); build_enquiry(); build_contact(); build_thanks(); build_404()
    build_sitemap()
    print(f"Built {len(built)} pages + sitemap.xml")
