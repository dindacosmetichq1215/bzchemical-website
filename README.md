# BZ Chemical — Website

The new website for **BZ CHEMICAL INDUSTRIES (M) SDN BHD**, a redesign of https://www.bzchemical.com/v2/.
It is plain HTML + CSS with a little JavaScript and a PHP form handler, so it runs on any normal web host, including WordPress hosting.

## Step 1 — Add the images (required, one time)

The pages already point to the right image files. The images themselves come from the current website. Run **one** of these from this folder:

```bash
bash scripts/download-assets.sh                                   # Mac / Linux
```
```powershell
powershell -ExecutionPolicy Bypass -File scripts\download-assets.ps1   # Windows
```

This downloads the logo, banners and photos into `assets/images/…` using the exact names listed in `assets/asset-manifest.csv`. If one fails, open its URL from that file in a browser, save the image, and rename it to the listed name.
Until the images are added, the site still displays properly: the logo shows as text and the banners show the navy pattern.

> Better logo: if the client has a high-resolution or vector logo, save it as `assets/images/brand/logo.png` (or update the file name in `scripts/build.py`).

## Step 2 — Put it on GitHub

```bash
git init
git add .
git commit -m "BZ Chemical website"
git branch -M main
git remote add origin https://github.com/<your-account>/bzchemical-website.git
git push -u origin main
```

## Step 3 — Put it live on your hosting

1. In your hosting **File Manager** (cPanel / hPanel / etc.), open `public_html/` (or a sub-folder such as `public_html/new/` to preview first).
2. Upload these files and folders: `index.html`, all the other `.html` files, the `products/` folder, the `assets/` folder, `send-enquiry.php`, `.htaccess`, `robots.txt`, `sitemap.xml`.
   You don't need to upload `content/`, `docs/`, `links/`, `scripts/`, `BUILD-PROMPT.md` or `README.md`.
3. **If WordPress is installed in the same folder:** don't overwrite WordPress's `.htaccess`. Paste the contents of this `.htaccess` **above** the `# BEGIN WordPress` line instead. Note that WordPress's own home page takes over `index.php`, while this site uses `index.html`. To show this site as the home page, either remove WordPress from that folder or set `DirectoryIndex index.html index.php` at the top of `.htaccess`.
4. Once the new site is live, rename or delete the old `/v2/` folder so that old links redirect to the new pages.

### Test after going live
- Open `online-enquiry.html`, send a test enquiry and confirm it arrives at **info@bzchemical.com**. If it doesn't arrive, ask the host to enable PHP `mail()`, or set `$FROM_EMAIL` in `send-enquiry.php` to a real mailbox on the domain.
- Open an old link such as `https://www.bzchemical.com/v2/index.php?option=com_content&view=article&id=83&Itemid=72`. It should land on **About Us**.
- Tap the phone number on a phone. It should start a call.

## Using it inside WordPress pages instead (optional)
Create one WordPress page per HTML file and paste the content between `<main>` and `</main>` into a **Custom HTML** block. Add `assets/css/style.css` under *Appearance → Customize → Additional CSS* (or a child theme), and load `assets/js/main.js` from the child theme. Every class starts with `bz-`, so it won't clash with the theme. Rebuild the enquiry form with Contact Form 7 using the same fields (they're listed in `BUILD-PROMPT.md` §6.7).

## Turning on WhatsApp (when the client gives a number)
Open `assets/js/main.js`, set `enabled: true` and `number: '60XXXXXXXXX'` (international format, no + or spaces). A green WhatsApp button then appears at the bottom-left of every page.

## Editing content later
All text lives in `content/*.json`. After editing, run `python3 scripts/build.py` to regenerate every page with the same header, footer and menus. Small one-off edits can also be made directly in the `.html` files.

## Folder guide

| Path | What it is |
|---|---|
| `index.html`, `about-us.html`, `our-company.html`, `products.html`, `business-partners.html`, `online-enquiry.html`, `contact-us.html`, `thank-you.html`, `404.html` | Site pages |
| `products/*.html` | The 15 product category pages |
| `assets/css/style.css` | All styling |
| `assets/js/main.js` | Menus, product search, form pre-fill and validation, WhatsApp switch |
| `assets/images/` | Logo, favicon, banners, photos (`brand`, `hero`, `pages`, `quicklinks`) |
| `send-enquiry.php` | E-mails the enquiry form to info@bzchemical.com |
| `.htaccess` | Redirects from old URLs, 404 page, caching, security |
| `sitemap.xml`, `robots.txt` | For Google |
| `content/` | Source text (JSON) used to build the pages |
| `scripts/` | Page builder + image download scripts |
| `links/` | Old → new URL map and the redirect rules on their own |
| `docs/AUDIT.md`, `BUILD-PROMPT.md` | The audit of the old site and the design specification |

## Decisions applied (from BUILD-PROMPT §14 defaults)
- Original text kept word-for-word, including typos and "ten years"/"12 years". Suggested fixes are in `content/corrections.json`.
- "Disinfectant" is hidden, because it had no content on the old site.
- "BZ Anti Foam" is listed under Detergent with a Request Specification button only (it has no description).
- WhatsApp is off, and the "Designed by designetworks.com" footer credit is kept.
