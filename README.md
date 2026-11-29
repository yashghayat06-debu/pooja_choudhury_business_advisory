# NEXORA — Responsive HTML Email Newsletter

## 1. Project Overview

A production-ready, responsive marketing email template built for the fictional technology brand **NEXORA** (*Systems Dispatch — Issue 42*). Designed with a clean navy, white, and electric-blue visual system, the newsletter presents eight structured sections inside a centered `600px` email container without relying on media queries, external CSS, embedded `<style>` blocks, CSS frameworks, or JavaScript.

### Included Sections in `index.html`
1. **Hidden Preheader** — Inbox preview snippet (`Issue 42: Introducing Nexora Core 4.0...`) with Outlook hide protection (`mso-hide: all`).
2. **Brand Header & Logo Text** — Geometric `N` badge, `NEXORA / SYSTEMS DISPATCH` wordmark, issue date (`<time datetime="2026-11">`), and `View online` link.
3. **Hero Banner & Telemetry Strip** — Q4 Keynote category pill, `<h1>` headline, introductory copy, hero image, and a 3-metric telemetry strip (`3.4x` Throughput, `-42%` p99 Latency, `38` Edge Regions).
4. **Featured Release** — Responsive 2-column announcement spotlight for *Nexora Core 4.0* with thumbnail, summary, and secondary pill CTA.
5. **Three Content Cards** — Responsive 3-column grid (*Adaptive Tensor Routing*, *Zero-Trust Cloud Mesh v2*, *Real-Time Telemetry API*) with bounded images, category tags, equalized heights, and aligned action links.
6. **Prominent Primary CTA** — High-contrast gradient card featuring a dual VML (`<v:roundrect>`) + bordered HTML CTA button (`Launch Live Sandbox →`).
7. **Community & Subscription Section** — Developer forum invite and teammate subscription buttons (`Join Developer Forum`, `Subscribe a Teammate`) that pair side-by-side on desktop/tablet and stack full-width on mobile.
8. **Footer** — Brand wordmark, 4 pill-styled social links (`GitHub`, `LinkedIn`, `X`, `YouTube`), `<address>` contact block, copyright notice, and `Manage Preferences`, `Unsubscribe`, and `Privacy Policy` placeholders.

---

## 2. Technologies Used

- **HTML5 (`<!DOCTYPE html>`)** with semantic elements (`<main>`, `<header>`, `<section>`, `<article>`, `<footer>`, `<nav>`, `<address>`, `<time>`, `<h1>`–`<h3>`, `<p>`).
- **Email-Safe Table Architecture** (`role="presentation"`, `cellpadding="0"`, `cellspacing="0"`, `border="0"`, `table-layout: fixed`).
- **Strictly Inline CSS (`style="..."`)** — Zero `<style>` tags, zero `@media` queries, zero external CSS files, zero CSS frameworks, zero JavaScript.
- **Media-Query-Free Fluid/Hybrid Responsiveness** — Fluid `width: 100%` + `max-width: 600px`, percentage/fluid `calc()` ("Fab Four") column breakpoints (`460px` and `500px` inner widths), and `<!--[if mso]>` ghost tables + `<v:roundrect>` VML fallback for Microsoft Outlook Desktop.

---

## 3. Project Structure

```text
Newsletter_Project/
├── index.html                      # Final self-contained HTML5 email template (inline CSS only)
├── images/                         # Reserved folder for self-hosted image assets (see Section 7)
├── reports/
│   ├── testing-report.md           # Static audit, W3C Nu HTML validation, and browser results
│   ├── email-compatibility.md      # Client risk assessment (Gmail, Outlook, Apple Mail)
│   └── project-summary.md          # Executive handoff summary
├── screenshots/
│   ├── desktop-1024-cards.png      # Verified 1024x800 rendering (Featured + 3-column cards)
│   ├── tablet-600-cards.png        # Verified 600x800 rendering (2-col & 3-col preserved)
│   ├── mobile-375-top.png          # Verified 375x812 rendering (Header + Hero + Telemetry)
│   └── mobile-375-bottom.png       # Verified 375x812 rendering (CTA + Community + Footer)
└── README.md                       # Documentation, maintenance, and handoff guide
```

> **Note on `images/`:** Currently `index.html` references HTTPS Unsplash image URLs (`https://images.unsplash.com/...`) so the template works standalone across email clients without broken local relative paths. Store local backups or brand assets in `images/` if migrating to your own CDN or ESP asset library.

---

## 4. How to Open the Newsletter

### Option A: Open Directly in a Browser
Double-click `index.html` or open its `file://` path directly in Google Chrome, Microsoft Edge, Mozilla Firefox, or Safari.

### Option B: Preview via Local HTTP Server
From the project root directory, run:

```powershell
python -m http.server 3000 --bind 127.0.0.1
```

Then open **http://127.0.0.1:3000/index.html** in any browser.

---

## 5. How to Test It

### Browser Responsive Verification
1. Open `index.html` (via `file://` or `http://127.0.0.1:3000/index.html`) in **Google Chrome** and **Mozilla Firefox**.
2. Open DevTools Responsive Mode (`Ctrl+Shift+M` in Chrome/Firefox).
3. Test at three key widths:
   - **`375px` (`375x812`)**: Confirm zero horizontal scrollbar, full-width stacked Featured Release and 3 Content Cards, equal full-width stacked Community buttons, and 1-row pill Footer social links.
   - **`600px` (`600x800`)**: Confirm zero overflow, 2-column Featured Release, and 3-column equal-height Content Cards.
   - **`1024px` (`1024x800`)**: Confirm centered `600px` card canvas, balanced spacing, and aligned card CTA links.

### Email Client Verification (Required Before Production Send)
Live inbox rendering in Gmail, Microsoft Outlook, and Apple Mail is **NOT TESTED** in this repository. Before sending to subscribers:
- Import `index.html` into your ESP (SendGrid, Postmark, Mailchimp, Customer.io) or testing suite (Litmus / Email on Acid).
- Review `reports/email-compatibility.md` for known risks (such as Gmail stripping `calc()` on mobile and Outlook Windows font inheritance).

---

## 6. How to Validate the HTML

1. Navigate to the **W3C Nu HTML Checker**: [https://validator.w3.org/nu/](https://validator.w3.org/nu/)
2. Under **Check by**, choose **file upload** and select `index.html` (or choose **text input** and paste the file contents).
3. Click **Check**.
4. **Expected Result:** `0` structural HTML5 errors. Only `4` intentional email-client exceptions (`xmlns:v`, `xmlns:o`, `mso-hide: all`, and `<!--[if !mso]><!-- -->` at line `396`) and obsolete HTML4 table presentation attribute notices (`cellpadding`, `cellspacing`, `border`, `width`, `bgcolor`, `align`, `valign`, `height`) appear for Outlook/legacy client support.

---

## 7. How to Replace Images

All 5 images in `index.html` use explicit HTML `width` attributes, responsive inline CSS (`display: block; width: 100%; height: auto;`), and descriptive `alt` text. When hosting assets in your own CDN or moving files out of `images/`, replace the `src` URLs with absolute `https://` URLs:

| # | Section | Current `src` URL (`index.html`) | Recommended Dimensions | `width` Attr | Line |
| --- | --- | --- | --- | --- | --- |
| 1 | Hero Banner | `https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=1120&h=580&q=80` | `1120 x 580` (`2x` for `554px` slot) | `554` | `128` |
| 2 | Featured Release | `https://images.unsplash.com/photo-1451187580459-43490279c0fa?auto=format&fit=crop&w=640&h=440&q=80` | `640 x 440` (`~1.45:1`) | `212` | `185` |
| 3 | Card 1 (Silicon) | `https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=600&h=380&q=80` | `600 x 380` (`1.58:1` uniform) | `174` | `257` |
| 4 | Card 2 (Cloud Edge) | `https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=600&h=380&q=80` | `600 x 380` (`1.58:1` uniform) | `174` | `295` |
| 5 | Card 3 (Dev Tools) | `https://images.unsplash.com/photo-1550751827-4bd374c3f58b?auto=format&fit=crop&w=600&h=380&q=80` | `600 x 380` (`1.58:1` uniform) | `174` | `333` |

> Keep the 3 card images at an identical aspect ratio (e.g., `600 x 380`) and keep descriptive `alt="..."` text on every `<img>` tag.

---

## 8. How to Update CTA & Article Links

All `22` clickable `<a>` links and the `<v:roundrect>` Outlook VML button use `https://example.com/nexora/placeholder-*` (or `mailto:hello@nexora-tech.example`) so you can search and replace them cleanly before sending:

| Link Purpose | Current Placeholder Destination | Lines in `index.html` |
| --- | --- | --- |
| Header Brand Logo | `https://example.com/nexora/placeholder-home` | `66` |
| View Online Link | `https://example.com/nexora/placeholder-view-in-browser` | `85` |
| Hero Image | `https://example.com/nexora/placeholder-keynote-release` | `127` |
| Featured Release Image & Button | `https://example.com/nexora/placeholder-core-4-announcement` | `184`, `200` |
| Card 1 Image & Link (*Adaptive Tensor Routing*) | `https://example.com/nexora/placeholder-adaptive-routing` | `256`, `273` |
| Card 2 Image & Link (*Zero-Trust Cloud Mesh v2*) | `https://example.com/nexora/placeholder-zero-trust-mesh` | `294`, `311` |
| Card 3 Image & Link (*Real-Time Telemetry API*) | `https://example.com/nexora/placeholder-telemetry-api` | `332`, `349` |
| **Primary CTA (VML Outlook + HTML Button)** | `https://example.com/nexora/placeholder-launch-sandbox` | **`391`, `400`** (update **both**) |
| Community: *Join Developer Forum* | `https://example.com/nexora/placeholder-community-forum` | `446` |
| Community: *Subscribe a Teammate* | `https://example.com/nexora/placeholder-subscribe-newsletter` | `455` |
| Social Pills (*GitHub, LinkedIn, X, YouTube*) | `https://example.com/nexora/placeholder-social-{github,linkedin,x,youtube}` | `488`–`491` |
| Contact Email | `mailto:hello@nexora-tech.example` | `510` |
| Footer Legal (*Preferences, Unsubscribe, Privacy*) | `https://example.com/nexora/placeholder-{preferences,unsubscribe,privacy}` | `522`, `524`, `526` |

---

## 9. Limitations & Email-Client Compatibility Notes

- **No `@media` Queries Constraint:** Responsive stacking on `375px` mobile uses inline `calc()` ("Fab Four") rules. Browsers and Apple Mail / Outlook.com stack cleanly; however, **Gmail strips inline `calc()`**, causing Gmail Mobile to fall back to desktop percentage columns (`42.5%` / `57%` and `33.1%`) rather than full-width stacking.
- **Classic Windows Outlook (Word Engine):** Rounded corners, gradients, `box-shadow`, and `min-height` are ignored; MSO ghost tables and `<v:roundrect>` preserve layout and primary CTA geometry, while table cells may inherit default Windows Outlook serif fonts unless `font-family` is repeated on individual text nodes.
- **Live Email Clients & Firefox:** Automated tests verified Chromium WebView (`375px`, `600px`, `1024px`) and W3C Nu HTML validation; **Mozilla Firefox**, **standalone desktop Google Chrome**, and **live Gmail / Outlook / Apple Mail inboxes** remain **`NOT TESTED`** (see `reports/testing-report.md` and `reports/email-compatibility.md`).
