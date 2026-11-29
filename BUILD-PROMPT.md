# BUILD PROMPT — BZ Chemical Website Redesign

> **Purpose of this file.** This is the complete specification for rebuilding https://www.bzchemical.com/v2/ as a modern, professional static website (HTML + CSS, with a small amount of vanilla JS and one PHP form handler). It covers the site from the first pixel of the header to the last line of the footer. The code will be written from this prompt and nothing else, so anything not written here should not appear on the new site.
>
> Companion files in this repository:
> - `content/*.json`: every word of site content, verbatim from the current site
> - `links/link-map.csv`: every old URL mapped to its new URL
> - `links/.htaccess-redirects`: 301 redirects so old links, bookmarks and Google results keep working
> - `assets/asset-manifest.csv` + `scripts/download-assets.*`: every image, with the file name and folder it goes to
> - `docs/AUDIT.md`: the full audit of the current site

---

## 0. The brief in one paragraph

Rebuild the BZ Chemical Industries (M) Sdn Bhd website with a **clean, modern, corporate-industrial design**, the kind used by today's specialty-chemical and hygiene manufacturers. It should feel trustworthy, technical and premium, never playful or flashy. **Keep all information, page names, menu labels, buttons, the logo, photos, contact details and conversion paths exactly as they are on the current site.** Only the presentation changes: layout, typography, colour use, spacing, responsiveness, navigation and usability. The result must work on phones, tablets and desktops, load fast, be accessible, and be easy to drop into a WordPress host.

---

## 1. Non-negotiable rules

1. **Content is verbatim.** All body text, product names, product descriptions, feature tables, mission/vision text, partner descriptions, addresses and numbers come from `content/*.json` exactly as written. Do not rewrite, summarise, "improve" or invent copy. (Typo handling is a pending client decision. See §14.)
2. **The only new words allowed** are the short structural labels and button texts listed in §11 ("Approved microcopy"). Nothing else.
3. **Keep every menu label and page name** as on the current site: *Home, About Us, Our Product, Our Company, Our Business Partners, Online Enquiry, Contact Us*.
4. **Keep every conversion point** listed in §9, with the same destination (form → info@bzchemical.com, email links, phone, map). Make them easier to use, never remove one.
5. **Keep the logo and existing photos** (`assets/images/…`). Do not use stock photos of people, AI images, or images of real brands.
6. **No third-party logos.** Raw-material suppliers (KOA, Huntsman, BASF, AkzoNobel, Rhodia) and petrol companies (Petronas, Shell, Mobil/Esso, BHP) appear **as text only**, exactly as in the source text.
7. **Old URLs must keep working** through 301 redirects (§12).
8. **Plain, portable code**: HTML5 + one CSS file + one small JS file + one PHP form handler. No frameworks, no jQuery, no build step required to deploy.

---

## 2. Design direction

**Mood:** precise, clean, confident, "laboratory-grade". Think of a modern industrial manufacturer's site: generous white space, crisp typography, a deep navy base, a clear blue accent kept from the current brand, fine line icons and subtle geometric detail.

**Avoid:** cartoon icons, bubbles and splashes, neon gradients, glassmorphism overload, autoplay carousels, parallax gimmicks, heavy drop shadows, emoji, stock "smiling worker" photos.

**Signature detail:** a faint **hexagonal (benzene-ring) line pattern**, used sparingly as a texture in the hero, the CTA band and the footer at 4–8% opacity. It signals "chemistry" without being literal or childish.

### 2.1 Colour tokens

Keep the current brand blue `#00A9DD` as the signature accent and build a professional palette around it.

| Token | Hex | Use |
|---|---|---|
| `--bz-navy-900` | `#0A2342` | Header utility bar, footer, hero overlay, headings on light |
| `--bz-navy-700` | `#13365F` | Hover states on navy, secondary dark surfaces |
| `--bz-blue-500` | `#00A9DD` | **Brand accent** (kept from current site): accent bars, icons, highlights, accent-button fill (with navy text) |
| `--bz-blue-600` | `#007BA7` | Text links and small blue text on white (passes AA contrast) |
| `--bz-blue-50` | `#E6F6FC` | Tinted panels, icon backgrounds, selected chips |
| `--bz-surface` | `#F4F8FB` | Alternate section background |
| `--bz-border` | `#DDE6EE` | Card borders, dividers, table lines |
| `--bz-text` | `#1B2A3A` | Body text |
| `--bz-muted` | `#5B6B7B` | Secondary text, captions |
| `--bz-white` | `#FFFFFF` | Base background |
| `--bz-green-600` | `#1E9E62` | Used **only** for feature tags like "Biodegradable" and form success states |
| `--bz-red-600` | `#C62828` | Form errors only |

Contrast rule: white text on `#00A9DD` fails WCAG, so accent buttons use **navy text on blue**, and primary buttons use **white text on navy**.

### 2.2 Typography (Google Fonts, `font-display: swap`)

- **Headings:** *Manrope*, 700/800, slight negative tracking (−0.01em to −0.02em)
- **Body & UI:** *Inter*, 400/500/600
- Fallback stack: `system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif`

| Role | Desktop | Mobile |
|---|---|---|
| H1 (hero) | 52px / 1.1 | 34px |
| H1 (inner page hero) | 42px / 1.15 | 30px |
| H2 (section title) | 34px / 1.2 | 26px |
| H3 (card / product name) | 22px / 1.3 | 19px |
| Eyebrow label | 13px, 600, uppercase, letter-spacing 0.12em, blue-600 | same |
| Body | 17px / 1.7 | 16px / 1.65 |
| Small / meta | 14px | 14px |

Max line length for paragraphs: ~70 characters (`max-width: 68ch`).

### 2.3 Layout and spacing

- Container: `max-width: 1200px`, side padding 24px desktop and 16px mobile. No horizontal scroll at any width down to 320px.
- 8px spacing scale (8, 16, 24, 32, 48, 64, 96). Section padding 96px desktop, 64px mobile.
- Radius: 12px cards, 8px buttons and inputs, 999px chips.
- Shadows: one soft level only (`0 1px 2px rgba(10,35,66,.06), 0 8px 24px rgba(10,35,66,.06)`), applied on card hover.
- Breakpoints (mobile-first): 480, 768, 1024, 1280.

### 2.4 Components (shared look)

- **Buttons:** Primary (navy bg, white text), Accent (blue-500 bg, navy text), Outline (navy border), Ghost/link. 48px tall, 600 weight, arrow icon on hover-slide. Visible focus ring: 3px `--bz-blue-500` outline offset 2px.
- **Cards:** white, 1px border, 12px radius, 24–32px padding. On hover: lift 2px + shadow + top accent bar in blue-500 (3px).
- **Section header:** eyebrow + H2 + optional intro paragraph, left-aligned on inner pages, centred on home sections.
- **Inner page hero ("page banner"):** height 280px desktop / 200px mobile. The page's original banner image as background, navy gradient overlay (left 92% → right 55% opacity), breadcrumb above H1, hexagon texture.
- **Breadcrumb:** `Home / Our Product / Degreaser`, 14px, white on banners.
- **Icons:** a custom inline-SVG **line icon set**, 24px grid, 1.75px stroke, round caps, drawn in one consistent style (spec in §8.3). Delivered as an inline `<svg><symbol>` sprite.
- **Motion:** gentle fade-up (12px, 400ms, ease-out) as sections enter the viewport via IntersectionObserver; hover transitions of 150–200ms. Everything is disabled under `prefers-reduced-motion: reduce`.

---

## 3. Site map and file structure

```
/ (site root)
├── index.html                      Home
├── about-us.html                   About Us
├── our-company.html                Our Company
├── products.html                   Our Product (category index)
├── products/
│   ├── degreaser.html
│   ├── detergent.html
│   ├── bleach.html
│   ├── freshener.html
│   ├── toilet-maintenance.html
│   ├── hand-soap.html
│   ├── body-care.html
│   ├── glass-cleaner.html
│   ├── floor-specialist.html
│   ├── food-sanitizer.html
│   ├── stripper.html
│   ├── auto-dishwash.html
│   ├── stainless-steel-cleaner.html
│   ├── car-care.html
│   └── oil-and-gas.html
├── business-partners.html          Our Business Partners
├── online-enquiry.html             Online Enquiry (form)
├── contact-us.html                 Contact Us (address + map)
├── thank-you.html                  Shown after the form is sent
├── 404.html                        Not-found page
├── send-enquiry.php                Form handler (emails info@bzchemical.com)
├── .htaccess                       301 redirects from old Joomla URLs + 404 + caching
├── sitemap.xml
├── robots.txt
└── assets/
    ├── css/style.css
    ├── js/main.js
    └── images/
        ├── brand/   logo.png, logo-footer.gif, favicon files
        ├── hero/    home-hero.jpg (+ more slideshow images if supplied)
        ├── pages/   about-us.jpg, our-company.jpg, products.jpg, business-partners.jpg, online-enquiry.jpg, contact-box.jpg
        └── quicklinks/ our-company.jpg, our-product.jpg, business-partners.jpg, online-enquiry.jpg
```

All internal links are **relative** (`products/degreaser.html`, `../contact-us.html`) so the site works at the domain root or in a sub-folder.

---

## 4. Global header (every page)

### 4.1 Utility bar (desktop ≥1024px; hidden on mobile)
Navy-900 background, 40px tall, 14px white/80% text, icons in blue-500.
- Left: phone icon **+603 - 6188 8477** (`tel:+60361888477`) · fax icon **Fax: +603 - 6184 1559** (plain text) · mail icon **info@bzchemical.com** (`mailto:info@bzchemical.com`)
- Right: map-pin icon **Batu Caves, Selangor, Malaysia** → `contact-us.html`

### 4.2 Main header (sticky)
White, 80px tall (64px after scrolling, with a subtle bottom border and shadow).
- **Left:** logo (`assets/images/brand/logo.png`), height 48–56px, links to `index.html`, `alt="BZ Chemical Industries (M) Sdn Bhd"`. The current logo is a 750×126 banner graphic, so crop or scale it to fit the header height. If the client supplies a vector or high-res logo, use that instead.
- **Centre/right nav** (16px Inter 500, navy; active page gets a 2px blue-500 underline):
  `Home` · `About Us` · `Our Product ▾` · `Our Company` · `Our Business Partners` · `Contact Us`
- **Right:** Accent button **Online Enquiry** → `online-enquiry.html`

### 4.3 "Our Product" mega-menu (desktop)
Opens on hover and on keyboard focus/click. Full-width white panel with 3 columns listing all product categories in the original order (§7). Each entry has its category icon and name. Footer row of the panel: link **View all products →** (`products.html`). Accessible: `aria-expanded`, Esc closes it, focus is trapped while open, and it closes when you click outside.

### 4.4 Mobile header (<1024px)
Logo left, hamburger right (44×44 tap target). The menu opens as a full-height slide-in panel from the right containing:
1. The 7 menu items (Home, About Us, Our Product, Our Company, Our Business Partners, Online Enquiry, Contact Us). **Our Product** is an accordion revealing the category list.
2. Contact block: tap-to-call phone, email, address.
3. Full-width **Online Enquiry** button.
Body scroll is locked while the panel is open, and Esc or the overlay tap closes it.

---

## 5. Global footer (every page)

Navy-900 background with the hexagon texture, white/75% text, links turn white on hover.

**Top row — CTA band** (above the footer, blue-50 or navy-700 panel spanning the container):
Left: H3 **"Need a quotation or product specification?"** · Right: buttons **Request Quotation** (→ `online-enquiry.html?type=quotation`) and **Call +603 - 6188 8477** (`tel:`).

**Four columns** (stacked on mobile):
1. **Brand:** footer logo (`logo-footer.gif`), then the legal name **BZ CHEMICAL INDUSTRIES (M) SDN BHD**, then the original site description: *"Manufacturer and Distributor of Industrial, Maintenance and Hygiene Cleaning Chemical for institutional. i.e Offices, Factory, Hotel, Hospital, Clinic, Houses etc."*
2. **Quick Links:** Home, About Us, Our Product, Our Company, Our Business Partners, Online Enquiry, Contact Us
3. **Our Product:** the 15 category links
4. **Contact Us:** address (4 lines), Tel (tel link), Fax, E-Mail (mailto), and a **Get Directions** link (Google Maps, new tab)

**Bottom bar** (thin top border, 14px):
- Left: `Copyright © <current year> BZ Chemical. All Rights Reserved.` The year is set by JS, with 2026 hard-coded as fallback.
- Right: `Designed by designetworks.com` → `http://www.designetworks.com/` (kept from the current site, pending client decision §14)
- Plus a **Back to top ↑** button (replaces the old "back to top" image).

---

## 6. Page-by-page specification

Every inner page has: header → page banner (with breadcrumb + H1) → content sections → CTA band → footer.

### 6.1 Home — `index.html`
`<title>BZ CHEMICAL INDUSTRIES (M) SDN BHD</title>` (same as the current site)

1. **Hero** (min-height 88vh desktop, 620px max-content; 560px mobile)
   - Background: `hero/home-hero.jpg` (original slideshow image) with navy gradient overlay + hexagon texture. If more slideshow images are supplied, use a **slow crossfade (7s, no arrows, pause on hover, off under reduced motion)**. With one image, no slider.
   - Eyebrow: **BZ CHEMICAL INDUSTRIES (M) SDN BHD**
   - H1: **Industrial, Maintenance and Hygiene Cleaning Chemicals**
   - Lead text: **Manufacturer and Distributor of Industrial, Maintenance and Hygiene Cleaning Chemical for Industrial, institutional. i.e Oil & Gas exploration, Food Factory, Hotel, Hospital, Clinic, etc.**
   - Buttons: **Explore Our Products** (accent → `products.html`) · **Request Quotation** (outline-white → `online-enquiry.html?type=quotation`)
   - Bottom edge: small scroll cue.

2. **Key facts strip** (white card overlapping the hero bottom by 48px, 4 equal cells with dividers; 2×2 on mobile). Every figure comes from the site's own text:
   - **Since 1996** — Founded December 1996
   - **15** — Product categories
   - **300+** — Petrol stations supplied
   - **British Standard** — Internationally formulated

3. **"BZ Chemical" intro** (2 columns: text 7/12, image 5/12)
   - Eyebrow: **About BZ Chemical** · H2: **BZ Chemical**
   - Both home paragraphs verbatim (`content/pages.json → home`)
   - Pull-out highlight card inside the text column: **Customized Chemical Program** + the sentence "…give us the unique ability to custom blend chemicals to meet our customers requirement…" (quoted from the same paragraph)
   - Button: **Read More About Us** → `about-us.html`
   - Image: `pages/our-company.jpg` in a 12px-radius frame with a blue-500 offset border accent

4. **Quick links** (4 cards in a row; 2×2 tablet; stacked mobile). This keeps the 4 image buttons from every page of the old site.
   Each card has the original image (`quicklinks/*.jpg`), title and arrow:
   **Our Company** → `our-company.html` · **Our Product** → `products.html` · **Our Business Partners** → `business-partners.html` · **Online Enquiry** → `online-enquiry.html`
   (The original images may contain baked-in text. If so, show them uncropped as the card's visual and keep the HTML title below for accessibility and SEO.)

5. **Our Product categories** (surface background)
   - Eyebrow **Our Product** · H2 **Product Categories** · intro: **Click The Categories Below to see details.**
   - Grid of 15 category cards (4 columns desktop, 3 tablet, 2 mobile): icon in a blue-50 rounded square, category name, "N products" count, arrow. Links to each category page.
   - Button: **View All Products** → `products.html`

6. **Industries we serve** (from Our Business Partners)
   - Eyebrow **Our Business Partners** · H2 **Industries We Serve** · intro: **Please select from the categories below for more details :**
   - 8 tiles (4×2 desktop, 2×4 mobile), each with an icon and the industry name, linking to `business-partners.html#<anchor>`.

7. **Quality** (navy section with hexagon texture, white text)
   - Eyebrow **Quality** · H2 **Internationally Formulated**
   - The QUALITY paragraph verbatim
   - Supplier names as outlined text chips (text only, no logos): KOA Chemical · Huntsman Corporation · BASF Chemical · AKZO NOBEL · RHODIA (spelling per §14 decision)

8. **CTA band** + **Footer** (global)

### 6.2 About Us — `about-us.html`
Title: `About Us | BZ Chemical` · Banner image `pages/about-us.jpg` · Breadcrumb Home / About Us · H1 **About Us**

1. **Mission & Vision**: two side-by-side cards (stacked on mobile), each with an icon, label (**MISSION** / **VISION**) and verbatim text.
   - The Vision card lists its 3 points as a check-icon list. In the 3rd point, keep **IN A WINNING ENVIRONMENT** in bold.
2. **Quality**: 2 columns: text verbatim on the left; on the right a panel "Raw materials imported from" with the 5 supplier names as chips, plus a "British Standard" badge-style tag (text only).
3. **Type of Business**: full-width blue-50 panel with an icon and the verbatim sentence. Below it, a row of 5 small chips naming the sectors from that sentence (Oil & Gas exploration · Food Factory · Hotel · Hospital · Clinic).
4. Button row: **Our Company** → `our-company.html` · **Our Product** → `products.html`
5. CTA band, footer.

### 6.3 Our Company — `our-company.html`
Title: `Our Company | BZ Chemical` · Banner `pages/our-company.jpg` · H1 **Our Company**

1. **Story**: the 3 paragraphs verbatim (first words **Bz Chemical** in bold, as in the original), next to a framed image (`pages/our-company.jpg`).
2. **Milestones timeline** (horizontal on desktop, vertical on mobile, blue-500 line and dots). Wording comes only from the paragraph text:
   - **December 1996**: Founded by a group of Malaysian entrepreneurs; began specializing in transportation and trading cleaning chemicals
   - **1998**: Branched out by manufacturing our products, using technologies from U.K and research and development
   - **May 2001**: Construction of a new manufacturing facility, moving into industrial hard surface water based cleaning chemicals
3. CTA band, footer.

### 6.4 Our Product — `products.html`
Title: `Our Products | BZ Chemical` · Banner `pages/products.jpg` · H1 **Our Product**

1. Intro line: **Click The Categories Below to see details.**
2. **Search box** ("Search products…"): live-filters the cards by category name **and** product names (data from attributes), with a "No products found" state. Optional progressive enhancement: with JS off, all cards are shown.
3. **Category cards** (3 columns desktop / 2 tablet / 1 mobile): icon, category name (H2-sized as H3), product count, then the first 4 product names as small chips plus "+N more", and a **View Details →** link. Order as in §7.
4. CTA band, footer.

### 6.5 Product category template — `products/<slug>.html` (×15)
Title: `<Category> | Our Product | BZ Chemical` (fixes the old lowercase titles such as "degreaser").

1. **Banner**: `pages/products.jpg` + breadcrumb **Home / Our Product / <Category>** + H1 **<Category>** + subline "N products".
2. **Two-column body** (desktop: sidebar 280px + content; mobile: single column):
   - **Sidebar (sticky)**: "Product Categories" list of all 15 with icons, current one highlighted (blue-50 bg, blue-500 left bar). On mobile it becomes a horizontally scrollable chip row under the banner.
   - **Content**:
     - **In-page product jump chips** (the old "Aromok | Grease Buster | …" links), one chip per product that actually exists on the page, linking to `#product-slug`. Sticky under the header while scrolling the content.
     - **Product cards**, one per product, in source order:
       - H2 product name (as in source, uppercase)
       - Description paragraph verbatim
       - If the product has a **Features/Benefits** (or **Advantages**) table, render it as a responsive 2-column **feature grid**: each row shows the feature name (bold, with a small icon) and the benefit text. On mobile, stack it. Keep the header labels **FEATURES / BENEFITS** or **ADVANTAGES** as in the source.
       - Action row: **Request Quotation** (accent) → `../online-enquiry.html?type=quotation&product=<Product Name>` · **Request Specification** (outline) → `…?type=specification&product=<Product Name>`
     - **Prev / Next category** navigation at the bottom (cards with category names).
3. CTA band, footer.

### 6.6 Our Business Partners — `business-partners.html`
Title: `Our Business Partners | BZ Chemical` · Banner `pages/business-partners.jpg` · H1 **Our Business Partners**

1. Intro: **Please select from the categories below for more details :**
2. **Index chips**: the 8 categories as anchor chips (sticky on scroll), labelled exactly as the original index list.
3. **8 sector sections**, alternating white and surface backgrounds, each with a large line icon, the sector title (H2), and the description verbatim. Each section has `id="<slug>"` **and** a hidden anchor `<span id="1"></span>` … `<span id="8"></span>` so old links like `…#3` still land on the right section.
4. **Back to top** button.
5. CTA band, footer.

### 6.7 Online Enquiry — `online-enquiry.html`
Title: `Online Enquiry | BZ Chemical` · Banner `pages/online-enquiry.jpg` · H1 **Online Enquiry**

Layout: form card 7/12 + side panel 5/12 (stacked on mobile, form first).

**Intro (verbatim):** *We are here to help and we aim to resolve any problem. Please fill in the email form below and one of our Customer Care team will get back to you as soon as possible.*

**Form**: `method="post"` `action="send-enquiry.php"`. Same fields, labels and order as the current site:

| # | Label (exact) | Field | Required |
|---|---|---|---|
| 1 | Enter your Name | `name`, text | Yes |
| 2 | E-mail address | `email`, email | Yes |
| 3 | Contact No (hp/Office) | `phone`, tel | Yes |
| 4 | *(checkbox group, legend "Enquiry Type")* Request Catalogue · Request Quotation · Specification | `type[]`, checkboxes | No |
| 5 | Message Subject | `subject`, text | Yes |
| 6 | Enter your Message | `message`, textarea (6 rows) | Yes |
| 7 | E-mail a copy of this message to your own address | `copy`, checkbox | No |
| — | *(hidden honeypot)* | `website`, hidden via CSS | must be empty |
| — | *(hidden timestamp)* | `ts` | anti-bot timing |

- Submit button: **Send Enquiry** (accent, full width on mobile).
- Client-side validation with inline error messages and `aria-live`; HTML5 `required` as a baseline.
- **Pre-fill from URL**: `?type=quotation|catalogue|specification` ticks the matching box; `&product=Aromok` fills Subject with *"Enquiry: Aromok"*. This powers all the "Request Quotation" buttons across the site.

**Side panel:** the original `pages/online-enquiry.jpg` image on top, then a contact card with Tel (tap to call), Fax, E-Mail (mailto) and address, with a link **View on Map** → `contact-us.html`.

### 6.8 Contact Us — `contact-us.html`
Title: `Contact Us | BZ Chemical` · Banner (use `pages/contact-box.jpg` or the navy hexagon pattern if that image is too small) · H1 **Contact Us**

1. **Two columns:**
   - **Left, address card:** **BZ CHEMICAL INDUSTRIES (M) SDN BHD**, then the address lines exactly as in the source; rows with icons for Phone (tel link), Fax, E-mail (mailto); buttons **Get Directions** (Google Maps directions URL, new tab) and **Online Enquiry**.
   - **Right, map:** responsive Google Maps embed (no API key needed), 16:10, 12px radius, `loading="lazy"`, `title="BZ Chemical location map"`.
     `https://www.google.com/maps?q=No.+41A,+Jalan+SG3/12,+Pusat+Bandar+Sri+Gombak,+68100+Batu+Caves,+Selangor,+Malaysia&output=embed`
2. CTA band, footer.

### 6.9 Thank-you — `thank-you.html`
Success icon, H1 **Thank You**, the line "Your enquiry has been sent. One of our Customer Care team will get back to you as soon as possible." (adapted from the enquiry intro), and buttons **Back to Home** and **Our Product**. `noindex`.

### 6.10 404 — `404.html`
H1 **Page Not Found**, short line, the 7 menu links and a product-category grid so visitors from old broken links still find their way. `noindex`.

---

## 7. Products (data in `content/products.json`)

Display order (same as the current Our Product page):

| # | Category | Slug | Products |
|---|---|---|---|
| 1 | Degreaser | degreaser | Aromok · Grease Buster · Solvent Degreaser · Safety Solvent · Cleaver (Concentrated Degreaser) |
| 2 | Detergent | detergent | Super Kleen · Noni · Silver Shine · Alkaline Cleaner · BZ Destainer · BZ Powercut · BZ Cream Cleaner · Multi Purpose Strawberry · BZ Powder Detergent |
| 3 | Bleach | bleach | Sodium Hypochlorite · BZ Saniklor · BZ Klorok · Swimming Pool Chlorine |
| 4 | Freshener | freshener | Strawberry · Lemon · Lavender · Apple · Floral Dream · Orange Freshener |
| 5 | Toilet Maintenance | toilet-maintenance | Pine Cleaner · Toilet Bowl Cleaner · Speedee Act · Deodorant Block |
| 6 | Hand Soap | hand-soap | Heavy Duty Hand Soap · BZ Industrial Hand Cleaner · Luxury Hand Soap · BZ Hand Soap · BZ Barrier Cream with Lanolin · BZ Biocidal Hand Soap |
| 7 | Body Care | body-care | BZ Hand & Body Shampoo |
| 8 | Glass Cleaner | glass-cleaner | Glass Cleaner · Super Glass Cleaner |
| 9 | Floor Specialist | floor-specialist | Mosaic Cleaner · Carpet Extraction Shampoo · Biotek Pine · Biotek Citrus · Biotek Odourless · Biotek Hard Surface Cleaner · BZ Floor Polish · BZ Floor Seal · BZ Poxy Seal · BZ Buffing Solution |
| 10 | Food Sanitizer | food-sanitizer | Heavy Duty Sanitizer · BZ Saniklor · BZ Hand Sanitizer |
| 11 | Stripper | stripper | BZ Quick Stripper |
| 12 | Auto Dishwash | auto-dishwash | BZ Auto Dishwash · BZ Rinseaid · Bravo |
| 13 | Stainless Steel Cleaner | stainless-steel-cleaner | BZ Stainless Steel Cleaner & Polish · Twinkle Tino |
| 14 | Car Care | car-care | Snow Car Shampoo · Engine Cleaner · Polish Tyre |
| 15 | Oil & Gas | oil-and-gas | Rigwash · BZ Oil Spills Dispersant (OSD) |
| — | Disinfectant | — | *No content exists on the current site. See §14 decision 3.* |

Products with feature tables: **Aromok, Super Kleen, Strawberry Freshener, BZ Biocidal Hand Soap** (Features/Benefits) and **BZ Poxy Seal** (Advantages).

Fixes to the old site's broken links, built in by design:
- "Stainless Steel Cleaner" now opens Stainless Steel Cleaner (it used to open Body Care).
- Every jump chip matches a product that exists on its page. "BZ Anti Foam" has no description, so it is handled per §14 decision 4.
- The category labelled "Others" on old category pages is shown as **Oil & Gas** everywhere.

---

## 8. Business partners, icons and imagery

### 8.1 Business-partner sectors (`content/partners.json`)
| Anchor | Old anchor | Title |
|---|---|---|
| food-factories | #1 | Food Factories / Manufacturer |
| petrol-stations | #2 | Petrol Station Operator |
| janitor-cleaning | #3 | Janitor and Cleaning Services Provider |
| commercial-building | #4 | Commercial Building & Maintenance Operator |
| food-chains-restaurants | #5 | Food Chains and Restaurants |
| hotel-resort | #6 | Hotel, Resort and Gold Club Operator |
| canopy-signboard | #7 | Canopy and Signboard Cleaning Company |
| oil-gas-rigwash | #8 | Oil and Gas Exploration Co/Rigwash |

### 8.2 Images
Use only the files listed in `assets/asset-manifest.csv`. Rules:
- Use `width`/`height` attributes to prevent layout shift and `loading="lazy"` on everything below the fold.
- Old images are low resolution, so **never upscale beyond their natural size** in content. In banners they sit behind the navy overlay, which hides softness. Apply `object-fit: cover`.
- Write meaningful `alt` text (e.g. "BZ Chemical manufacturing" for the company image). Decorative images get `alt=""`.
- Favicon: generate from the "BZ" part of the logo (32px, 180px apple-touch, 512px) in navy/blue.

### 8.3 Icon set (custom inline SVG, one consistent line style)
- **Categories:** Degreaser (droplet + slash), Detergent (bottle with bubbles of simple circles), Bleach (drop with plus), Freshener (leaf + airflow lines), Toilet Maintenance (toilet outline), Hand Soap (pump dispenser), Body Care (hand + droplet), Glass Cleaner (window pane with shine), Floor Specialist (floor tiles + shine), Food Sanitizer (shield + check), Stripper (layers peeling), Auto Dishwash (plate + spray), Stainless Steel Cleaner (pot with sparkle), Car Care (car outline), Oil & Gas (offshore rig).
- **Sectors:** factory, fuel pump, mop/bucket, office building, chef hat/cloche, hotel bed, signboard, rig.
- **UI:** phone, fax, mail, map-pin, arrow-right, chevron-down, menu, close, check, search, arrow-up.

---

## 9. Conversion points — keep all of them

| # | Conversion point on current site | Destination (unchanged) | New treatment |
|---|---|---|---|
| 1 | **Online Enquiry form** | Email to **info@bzchemical.com** | Same fields; modern validated form; PHP handler; thank-you page; pre-fill from product buttons |
| 2 | Online Enquiry menu item + image button | Enquiry page | Header CTA button on every page + quick-link card + mobile menu button |
| 3 | **E-Mail: info@bzchemical.com** (sidebar, every page) | `mailto:info@bzchemical.com` | Utility bar, footer, contact page, enquiry side panel |
| 4 | **Tel: +603 - 6188 8477** (plain text before) | Phone | Now tap-to-call `tel:+60361888477` everywhere |
| 5 | **Fax: +603 - 6184 1559** | Display only | Kept in utility bar, footer, contact page |
| 6 | Contact Us page + map | Company address | Working Google Maps embed + **Get Directions** link |
| 7 | 4 quick-link image buttons | Our Company / Our Product / Our Business Partners / Online Enquiry | Home quick-link cards; links also in footer |
| 8 | Footer credit link | http://www.designetworks.com/ | Kept (pending §14) |
| 9 | Request Catalogue / Quotation / Specification options | Inside the form | Also exposed as buttons on every product card and in the CTA band |

**WhatsApp / social media:** the current site has **no WhatsApp link, no social media links and no other external landing pages**. None will be added unless the client provides them (§14 decision 5). The code should include a ready-made, **disabled** floating WhatsApp button (`https://wa.me/<number>?text=…`), switched on by setting one variable in `main.js`, so it can go live in seconds once a number is confirmed.

---

## 10. Technical requirements

### 10.1 Code
- Semantic HTML5: `header`, `nav`, `main`, `section`, `article`, `footer`; one `h1` per page; logical heading order.
- **All CSS classes prefixed `bz-`** and all custom properties `--bz-*`, so the CSS can be pasted into a WordPress theme without clashing.
- One stylesheet, `assets/css/style.css`, organised: tokens → reset → base → layout → components → pages → utilities. Commented section headers. Target under 40KB unminified.
- One script, `assets/js/main.js`, vanilla ES2017, deferred, under 10KB. It handles: mobile menu, mega-menu, sticky header state, scroll-reveal, product search filter, form validation + URL pre-fill, footer year, back-to-top, optional WhatsApp button.
- **The site must remain fully usable with JavaScript disabled**: navigation links work, content is visible, and the form submits.
- No external dependencies except Google Fonts.

### 10.2 Form handler — `send-enquiry.php`
- Accepts POST only, sanitises every field, validates email, and rejects the submission if the honeypot is filled or it arrives in under 3 seconds.
- Sends a plain-text email to **info@bzchemical.com**: subject `Website Enquiry: <Message Subject>`, body listing every field and the ticked enquiry types, `Reply-To` set to the visitor's email.
- If "E-mail a copy…" is ticked, sends a copy to the visitor, but only after the honeypot and timing checks pass.
- On success, redirects to `thank-you.html`. On failure, redirects back with `?error=1` and the form shows an error message.
- Recipient address and site name are configurable at the top of the file.
- *WordPress alternative:* if the site is moved into WordPress pages, recreate the same fields in **Contact Form 7** or **WPForms** (field list in §6.7) with mail sent to info@bzchemical.com.

### 10.3 SEO
- Keep the current meta description and meta keywords (in `content/site.json`) on Home. Inner pages get a unique description built from their own first sentence.
- Every page has a `<link rel="canonical">`, Open Graph tags (title, description, image = home hero), and `lang="en"`.
- JSON-LD `LocalBusiness`/`Organization` on Home and Contact: name, address, telephone, faxNumber, email, foundingDate 1996-12, URL.
- Provide `sitemap.xml` (all pages) and `robots.txt` (allow all, sitemap line).
- 301 redirects from every old URL (§12).

### 10.4 Accessibility (WCAG 2.1 AA)
- Skip-to-content link, visible focus styles, keyboard-operable menus, `aria-current="page"` on the active nav item.
- Colour contrast at least 4.5:1 for text, form labels always visible (no placeholder-only labels), error messages linked with `aria-describedby`.
- Tap targets of at least 44×44px, and nothing smaller than 14px text.

### 10.5 Performance
- Target Lighthouse ≥ 90 on mobile for Performance, Accessibility, Best Practices and SEO.
- `preconnect` to Google Fonts and load only the needed weights. Load the hero image with `fetchpriority="high"` and lazy-load everything else.
- `.htaccess`: gzip/deflate, browser caching for CSS/JS/images, and `ErrorDocument 404 /404.html`.

### 10.6 Browser support
The latest two versions of Chrome, Edge, Safari (macOS + iOS) and Firefox, plus Samsung Internet.

---

## 11. Approved microcopy (the only new text allowed)

Section labels and buttons: *About BZ Chemical, Product Categories, View All Products, Industries We Serve, Internationally Formulated, Read More About Us, Explore Our Products, Request Quotation, Request Specification, View Details, Search products…, No products found, Product Categories (sidebar), Enquiry Type, Send Enquiry, View on Map, Get Directions, Back to top, Back to Home, Thank You, Page Not Found, Need a quotation or product specification?, Call +603 - 6188 8477, Quick Links, N products, Milestones, Raw materials imported from, Previous category, Next category*.

Key-facts labels: *Since 1996, Founded December 1996, Product categories, Petrol stations supplied, British Standard, Internationally formulated*.

Hero H1 *"Industrial, Maintenance and Hygiene Cleaning Chemicals"* is condensed from the site's own "Type of Business" sentence.

---

## 12. Redirects (keep old links alive)

Every old Joomla URL is 301-redirected to its new page. See `links/link-map.csv` for the full list and `links/.htaccess-redirects` for ready-to-paste Apache rules. Highlights:

| Old | New |
|---|---|
| `/v2/` and `/v2/index.php` (any frontpage) | `/` |
| `…id=83…` | `/about-us.html` |
| `…id=86…` | `/products.html` |
| `…id=84…` | `/our-company.html` |
| `…id=85…` | `/business-partners.html` |
| `…com_qcontacts…` | `/online-enquiry.html` |
| `…com_google…` | `/contact-us.html` |
| `…id=101…` … `…id=103…` and `…id=87–100…` | the matching `/products/<slug>.html` |

Note: article **95** is Body Care, so the old wrong "Stainless Steel" link resolves to Body Care, which is the page it always showed. Article **88** goes to Stainless Steel Cleaner.

---

## 13. Deployment options (for the README)

**Option A — Static upload (recommended, simplest):** upload the repository contents (except `docs/`, `content/`, `links/`, `scripts/`) to `public_html/` on the WordPress host, or to a sub-folder for preview. PHP is already available on WordPress hosting, so the form works immediately. Merge `links/.htaccess-redirects` into the root `.htaccess`. If WordPress is already installed in the same folder, put the static rules **above** the `# BEGIN WordPress` block.

**Option B — Inside WordPress:** create one WordPress page per HTML file, paste each page's `<main>` content into a *Custom HTML* block, add `style.css` to *Appearance → Customize → Additional CSS* (or a child theme), enqueue `main.js` in the child theme, and rebuild the form in Contact Form 7. The `bz-` prefix keeps the styles from colliding with the theme.

**GitHub:** the repository is self-contained. Images go in `assets/images/<folder>/` with the exact file names in `assets/asset-manifest.csv`. Run `scripts/download-assets.sh` (Mac/Linux) or `scripts/download-assets.ps1` (Windows) once to fetch them from the current site.

---

## 14. Open decisions for the client (answer before coding)

| # | Question | Default if no answer |
|---|---|---|
| 1 | **Typos** in the original text (e.g. "Gold Club" → Golf Club, "Hunstman" → Huntsman, "biogradable", "Steak-free" → Streak-free, "single park" → single pack). Fix them, or keep the text 100% verbatim? A full list is in `content/corrections.json`. | Keep verbatim |
| 2 | **Outdated claims**: "For the past ten years…" (Home) and "More than 12 years of experience…" (Our Company). The company dates from 1996, so these now read as 30 years. Update or keep? | Keep verbatim |
| 3 | **Disinfectant** category: shown on the old site but has no content. Hide it, or show a card that opens the enquiry form ("Enquire for details")? | Hide |
| 4 | **BZ Anti Foam**: listed in the Detergent menu with no description. Omit it, or list the name with a "Request Specification" button only? | List name + Request Specification button |
| 5 | **WhatsApp**: the current site has none. Does the client want a WhatsApp button? If so, which number? | Disabled |
| 6 | **Footer credit** "Designed by designetworks.com": keep it, or replace it with your own credit? | Keep |
| 7 | **Logo**: can the client supply the original high-resolution or vector logo? The current one is a 750×126 web banner. | Use current file |
| 8 | **Hero slideshow**: only `img-0.jpg` is publicly visible. Does the client have the other slideshow images? | Single static hero |
| 9 | **Deployment**: Option A (static upload) or Option B (inside WordPress pages)? | Option A |

---

## 15. Definition of done

- [ ] All 24 HTML pages built (Home, About Us, Our Company, Our Product, 15 categories, Business Partners, Online Enquiry, Contact Us, Thank-you, 404), plus `send-enquiry.php`.
- [ ] Every word of content matches `content/*.json` (spot-check 10 random products against the old site).
- [ ] Every conversion point in §9 works: form email received, `tel:` dials, `mailto:` opens, map loads, directions open.
- [ ] Every old URL in `links/link-map.csv` returns 301 to the right page.
- [ ] No horizontal scroll from 320px to 1920px; menus work by touch, mouse and keyboard.
- [ ] Lighthouse mobile ≥ 90 in all four categories; no console errors; HTML validates.
- [ ] Works with JavaScript disabled.
- [ ] Images load from `assets/images/` (no hot-linking to the old site).
