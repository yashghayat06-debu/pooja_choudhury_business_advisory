# QA Testing Report — NEXORA HTML Email Newsletter

- **Target File:** `index.html` (`44,085` bytes, `553` lines)
- **Preview Server Tested:** `http://127.0.0.1:3000/index.html`
- **Audit Scope:** Static HTML/CSS compliance, W3C Nu HTML Checker validation, and multi-viewport browser testing (`375px`, `600px`, `1024px`).
- **Status Legend:**
  - `TESTED — PASS` / `TESTED — PASS WITH EXCEPTIONS`: Directly executed and verified against the final `index.html` file.
  - `NOT TESTED`: Not executed in this environment; manual steps are provided.
  - `POTENTIAL RISK`: Observed behavior or constraint that may impact downstream environments (also covered in `reports/email-compatibility.md`).

---

## 1. Code, Structure & Compliance Audit (`TESTED`)

All automated static checks ran via Python audit script (`qa_audit.py`) against the final `44,085`-byte `index.html`.

| # | Audit Check | Status | Observed Result |
| --- | --- | --- | --- |
| 1 | HTML code completeness & size | `TESTED — PASS` | `553` lines, `44,085` bytes, HTML5 doctype (`<!DOCTYPE html>`), all 8 newsletter sections present. |
| 2 | HTML structure & tag balance | `TESTED — PASS` | `0` unclosed tags and `0` mismatched closing tags outside conditional comments. Semantic tags used: `1 <main>`, `1 <header>`, `5 <section>`, `3 <article>`, `1 <footer>`, `1 <nav>`, `1 <address>`, `1 <time>`, `1 <h1>`, `4 <h2>`, `3 <h3>`, `11 <p>`. |
| 3 | Image `alt` attributes | `TESTED — PASS` | `5/5` `<img>` tags include non-empty, descriptive `alt` text (`77` to `93` characters each). |
| 4 | Image responsive sizing | `TESTED — PASS` | All `5` images use `display: block; width: 100%; height: auto;` plus explicit HTML `width` attributes (`554`, `212`, `174` x3); hero image sets `max-width: 554px;`; remote Unsplash URLs are bounded (`w=1120`, `w=640`, `w=600`). |
| 5 | CTA & article links | `TESTED — PASS` | `22/22` `<a>` elements have valid `href` targets (`21` clickable `https://example.com/nexora/placeholder-*` links with `target="_blank"`, plus `1` `mailto:hello@nexora-tech.example` link). |
| 6 | Horizontal overflow check | `TESTED — PASS` | `0` overflowing elements across `375x812`, `600x800`, and `1024x800` in Chromium WebView. |
| 7 | Font readability & spacing | `TESTED — PASS` | Body copy uses `13px–15px` with `19px–24px` line heights; headings use `15px–31px` (`20px–38px` line heights); footer/metadata uses `11px–12px`; eyebrow labels use `10px–11px` uppercase. (`1px` font/line height appears only on the intentionally hidden preheader and `3px` accent divider). |
| 8 | Inline CSS compliance | `TESTED — PASS` | `0` layout/content tags missing `style="..."` attributes (excluding structural non-styled tags `html`, `head`, `meta`, `title`, `body`, `tr`, `time`). |
| 9 | Forbidden technologies check | `TESTED — PASS` | `0` matches for `<style`, `@media`, `<script`, `<link`, `javascript:`, `on*=` inline handlers, `bootstrap`, or `tailwind`. |
| 10 | Email-friendly table layout | `TESTED — PASS` | Outer full-width wrapper table + centered `max-width: 600px` card table (`role="presentation"`, `cellpadding="0"`, `cellspacing="0"`, `border="0"`), MSO ghost tables (`<!--[if mso]>`), and Outlook VML CTA button (`<v:roundrect>`). |

### Checked Images Inventory (`TESTED`)

| # | Placement | URL Width/Height Params | `width` Attr | `alt` Length | Load Status (Chromium) |
| --- | --- | --- | --- | --- | --- |
| 1 | Hero Banner | `w=1120&h=580&q=80` | `554` | 91 chars | `TESTED — PASS` (`554 x 287.66` at `1024px`) |
| 2 | Featured Release | `w=640&h=440&q=80` | `212` | 93 chars | `TESTED — PASS` (`211.04 x 145.59` at `1024px`) |
| 3 | Card 1 (Silicon) | `w=600&h=380&q=80` | `174` | 85 chars | `TESTED — PASS` (`173.88 x 110.11` at `1024px`) |
| 4 | Card 2 (Cloud Edge) | `w=600&h=380&q=80` | `174` | 77 chars | `TESTED — PASS` (`173.88 x 110.11` at `1024px`) |
| 5 | Card 3 (Dev Tools) | `w=600&h=380&q=80` | `174` | 82 chars | `TESTED — PASS` (`173.88 x 110.11` at `1024px`) |

---

## 2. Issues Found & Fixed During QA

### Fixes Completed in Earlier Review Passes
1. **Mobile Horizontal Overflow (`375px`)**: Replaced fixed `min-width: 288px` / `224px` / `185px` column constraints and non-wrapping 2-`<td>` Community button table with percentage `min-width` (`42.5%`, `57%`, `33.1%`), `table-layout: fixed`, `box-sizing: border-box`, and fluid inline-block Community button wrappers (`224px` desktop/tablet, `100%` stacked on mobile).
2. **Card Height & CTA Baseline Parity (`1024px` & `600px`)**: Equalized card title wrapping (`"Zero-Trust Cloud Mesh v2"`, `min-height: 40px`) and card body copy (`"Stream structured hardware telemetry straight into your CI/CD pipelines."`, `min-height: 57px`) so all three `<article>` cards share identical height and CTA baseline alignment at both `1024px` and `600px`.
3. **Footer Social Link Dangling Bullet (`375px`)**: Replaced bullet-separated links (`GitHub • LinkedIn • X (Twitter) •` / `YouTube`) with pill-styled `inline-block` links (`GitHub`, `LinkedIn`, `X`, `YouTube`) that sit cleanly on one centered row at `375px`.

### HTML5 Validation Fixes Applied in This QA Pass (`index.html`)
4. **Duplicate Charset Declaration (`Line 5`)**: Removed `<meta http-equiv="Content-Type" content="text/html; charset=UTF-8">` while keeping HTML5 `<meta charset="UTF-8">` (resolved W3C Nu error).
5. **Missing `content` Attribute on Apple Reformatting Meta (`Line 8`)**: Updated `<meta name="x-apple-disable-message-reformatting">` to `<meta name="x-apple-disable-message-reformatting" content="">` (resolved W3C Nu error).
6. **Invalid `<main>` Nesting Inside `<td>` (`Line 39`)**: Moved `<main>` out of the outer table cell to wrap the outer canvas `<table>` directly inside `<body>`, replacing the inner wrapper with a `<div>` (`max-width: 600px`) (resolved W3C Nu hierarchy error).

---

## 3. W3C Nu HTML Checker Validation (`TESTED`)

- **Tool:** W3C Nu HTML Checker API (`https://validator.w3.org/nu/?out=json`, version `26.11.28`)
- **Initial Run (before HTML5 fixes):** `7` errors, `172` warnings/notices
- **Final Run (after HTML5 fixes):** `4` errors, `172` warnings/notices (`TESTED — PASS WITH EMAIL EXCEPTIONS`)

### Remaining W3C Nu Errors (Intentional Email-Compatibility Exceptions)

| # | Line | W3C Nu Message | Reason Retained (`POTENTIAL RISK` if Removed) |
| --- | --- | --- | --- |
| 1 | 2 | `Attribute “xmlns:v” not allowed here.` | Required by Microsoft Outlook Desktop for VML (`<v:roundrect>`) rounded CTA rendering. |
| 2 | 2 | `Attribute “xmlns:o” not allowed here.` | Required by Microsoft Outlook Desktop for `<o:OfficeDocumentSettings>` DPI scaling. |
| 3 | 26 | `CSS: “mso-hide”: Property “mso-hide” doesn't exist.` | Required on the preheader `<div>` so Outlook Desktop does not render hidden preheader text in the message body. |
| 4 | 396 | `Saw “<!--” within a comment. Probable cause: Nested comment (not allowed).` | Standard `<!--[if !mso]><!-- -->` downlevel-revealed conditional comment hiding the HTML gradient CTA button from Outlook Desktop while showing the VML `<v:roundrect>` button instead. |

### Remaining W3C Nu Warnings Summary (`172` total)
- `171` warnings for obsolete HTML4 table presentation attributes (`align` 40x on `td` + 2x on `table`, `valign` 40x on `td`, `cellpadding` 17x, `cellspacing` 17x, `border` 17x on `table`, `width` 15x on `table` + 4x on `td`, `bgcolor` 11x on `td` + 5x on `table`, `height` 3x on `td`). Retained intentionally alongside inline CSS because legacy email clients strip or ignore modern CSS replacements.
- `1` warning (`The document is not mappable to XML 1.0 due to two consecutive hyphens in a comment`) triggered by `<!--[if !mso]><!-- -->` at line 396.

### Manual W3C Nu Validation Steps (For Client Sign-Off)
1. Open `https://validator.w3.org/nu/` in a browser.
2. In the **Check by** dropdown, choose **file upload** (select `index.html`) or **text input** (paste the full source of `index.html`).
3. Click **Check**.
4. Confirm that **only** the 4 documented MSO/VML exceptions (`xmlns:v`, `xmlns:o`, `mso-hide`, and line 396 conditional comment) and obsolete table-attribute warnings appear.

---

## 4. Browser Testing Matrix (Separated from Email-Client Assessment)

| Browser | `375px` (`375x812`) | `600px` (`600x800`) | `1024px` (`1024x800`) | Status & Notes |
| --- | --- | --- | --- | --- |
| **Built-in Chromium WebView** (Blink engine via browser inspector) | `TESTED — PASS` | `TESTED — PASS` | `TESTED — PASS` | Tested against `http://127.0.0.1:3000/index.html` after final HTML5 edit. `HTTP 200`, `0` failed requests, `5/5` images visible, `0` horizontal overflow at all 3 widths. |
| **Google Chrome (Standalone Desktop App)** | `NOT TESTED` | `NOT TESTED` | `NOT TESTED` | `chrome.exe` is installed at `C:\Program Files\Google\Chrome\Application\chrome.exe` and shares Chromium's Blink engine, but the standalone Chrome desktop binary was not separately launched. |
| **Mozilla Firefox (Gecko Engine)** | `NOT TESTED` | `NOT TESTED` | `NOT TESTED` | Mozilla Firefox is **not installed** on this Windows system (`Get-Command firefox` and App Paths registry returned empty). |

### Observed Chromium WebView Measurements (After Final Edit)

| Viewport | Max Element Right | Overflow? | `<main>` Size | Featured Release Layout | 3 `<article>` Card Sizes & CTA Alignment | Community Buttons | Footer Social Pills |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **`1024x800`** | `1008.8px <= 1024px` | None (`0`) | `1008.8 x 2358.78px` | 2-column side-by-side | All 3 equal **`175.48 x 324.31px`**; all 3 CTAs aligned at **`y=1458.58`** | Equal `212 x 39.6px` side-by-side | 4 pills on 1 centered row |
| **`600x800`** | `584.8px <= 600px` | None (`0`) | `584.8 x 2336.29px` | 2-column side-by-side (`197.78px` img + `269.35px` heading) | All 3 equal **`165.15 x 317.78px`**; all 3 CTAs aligned at **`y=1436.09`** | Equal `212 x 39.6px` side-by-side | 4 pills on 1 centered row |
| **`375x812`** | `360.0px <= 375px` | None (`0`) | `360.0 x 3580.24px` | Full-width stacked (`256.80 x 177.05px` img above heading) | Stacked full-width, all 3 equal **`298.40 x 383.16px`** | Stacked equal **`298.40 x 39.60px`** | All 4 pills on 1 centered row (`y=3298.84`) |

### Manual Testing Procedure for Google Chrome & Mozilla Firefox
1. Ensure the local preview server is running in `c:\poojachoudhury` (`python -m http.server 3000 --bind 127.0.0.1`), or open `index.html` directly via `file://`.
2. Open `http://127.0.0.1:3000/index.html` in **Google Chrome** and **Mozilla Firefox**.
3. Open DevTools Device Mode (`Ctrl+Shift+M` in Chrome; `Ctrl+Shift+M` Responsive Design Mode in Firefox).
4. Test each target width (`375x812`, `600x800`, `1024x800`):
   - Confirm no horizontal scrollbar appears (`document.documentElement.scrollWidth <= window.innerWidth`).
   - Confirm `calc()` Fab Four breakpoints keep 2-column Featured Release and 3-column Cards side-by-side at `600px` and `1024px`, and stack cleanly full-width at `375px`.
   - Confirm Gecko (`Firefox`) font metrics match 4-line card wrapping at `600px` and `1024px` without uneven card bottoms.
