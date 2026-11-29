# Email Client Compatibility Assessment — NEXORA Newsletter

- **Target File:** `index.html`
- **Scope:** Assessment of email-client rendering behavior across **Gmail**, **Microsoft Outlook**, and **Apple Mail**.
- **Important Testing Status Notice:**
  - Live inbox rendering in **Gmail**, **Microsoft Outlook**, and **Apple Mail** is **`NOT TESTED`** in this workspace (no live ESP send, Litmus, or Email on Acid test run was performed).
  - All client-specific entries below reflect **`NOT TESTED`** live status combined with **`POTENTIAL RISK`** engineering analysis based on the actual markup and inline CSS present in `index.html`.

---

## 1. Executive Compatibility Summary

| Email Client Family | Live Test Status | Overall Risk Rating | Primary Area to Watch |
| --- | --- | --- | --- |
| **Gmail** (Webmail, Android, iOS, GANGA) | `NOT TESTED` | Medium (`POTENTIAL RISK`) | Inline `calc()` stripping disables single-column mobile stacking without `@media` queries; Dark Mode color inversion. |
| **Microsoft Outlook** (Windows Desktop Word Engine, Mac, Web) | `NOT TESTED` | Medium (`POTENTIAL RISK`) | Classic Windows Outlook ignores `border-radius`, gradients, `max-width`, and `min-height`; relies on MSO ghost tables and VML fallback. |
| **Apple Mail** (macOS, iOS, iPadOS) | `NOT TESTED` | Low (`POTENTIAL RISK`) | Strong WebKit support for `calc()`, gradients, and `border-radius`; minor risk of forced Dark Mode tinting or image-blocked pre-load height. |

---

## 2. Gmail Assessment (`NOT TESTED`)

Covers Gmail Web (desktop browsers), Gmail iOS/Android apps (Gmail accounts), and Gmail App for non-Gmail accounts (GANGA / IMAP).

### Risk Breakdown
1. **Table Layouts (`Low Risk`):**
   - Nested `role="presentation"` tables with `cellpadding="0"`, `cellspacing="0"`, `border="0"`, and `border-collapse` render reliably across Gmail Web and mobile apps.
   - `table-layout: fixed` is properly scoped to single-column or explicit-percentage tables so cells do not collapse unexpectedly.
2. **Inline CSS (`Low-Medium Risk`):**
   - Strictly inline CSS without `<style>` blocks avoids Gmail's `<head>` style-stripping limits (such as Gmail GANGA / older IMAP accounts).
   - `POTENTIAL RISK`: Duplicate fallback declarations (e.g., `background-color: #0B172F; background-color: rgba(9, 19, 38, 0.55);`) depend on Gmail's sanitizer keeping valid hex fallbacks when `rgba()` or `linear-gradient()` is unsupported or modified.
3. **Image Loading (`Low-Medium Risk`):**
   - Gmail caches external HTTPS images through Google's image proxy (`googleusercontent.com`); Unsplash CDN URLs (`https://images.unsplash.com/photo-...`) load well, though initial proxy fetch adds slight latency.
   - `POTENTIAL RISK`: Because `height` HTML attributes are omitted in favor of `style="height: auto;"`, if images are disabled by user preference, collapsed `<img>` boxes fall back to `alt` text size rather than reserving full image aspect height.
4. **Buttons (`Low Risk`):**
   - Gmail hides `<!--[if mso]>` VML `<v:roundrect>` blocks and renders the standard bordered/gradient table CTA (`Launch Live Sandbox →`), the secondary Featured pill button, and the inline-block Community buttons cleanly.
5. **Font Rendering (`Low Risk`):**
   - Gmail Web uses `Roboto` / `Arial` and strips unsupported system tokens safely down to `Roboto, Helvetica, Arial, sans-serif`.
6. **Width Handling (`Medium–High POTENTIAL RISK`):**
   - **`calc()` Stripping Risk:** `index.html` uses CSS `calc((460px - 100%) * 460)` and `calc((500px - 100%) * 500)` (the "Fab Four" technique) to stack columns without `@media` queries. Gmail's CSS sanitizer commonly **strips `calc()`** from inline `style` attributes.
   - **Impact when `calc()` is stripped:** Elements fall back to the preceding `width` and `min-width` values (`42.5%` / `57%` on Featured Release, `33.1%` on the 3 Content Cards, `224px` on Community buttons). On **Gmail Desktop Web**, the 2-column and 3-column layouts remain clean; on **Gmail Mobile (`360px–412px`)**, Featured Release (`42.5%` / `57%`) and the 3 Content Cards (`33.1%` = ~`100px` wide per card) may render side-by-side in very narrow columns instead of stacking full-width, because `@media` queries were disallowed by project constraints. (The `224px` Community buttons will still wrap vertically because `224 * 2 > 360`.)
7. **Unsupported CSS Features (`Low-Medium Risk`):**
   - `box-shadow` may be stripped in some Gmail surfaces (cards still retain crisp `1px solid #E2E8F0` / `#D5DFEC` borders).
   - Gmail Android/iOS Dark Mode may auto-invert `#FFFFFF` and `#F8FAFC` backgrounds and darken or invert `#0B1528` navy sections despite `<meta name="color-scheme" content="light">`.

---

## 3. Microsoft Outlook Assessment (`NOT TESTED`)

Covers **Outlook Desktop for Windows (2016/2019/2021/365 — Microsoft Word rendering engine)**, **New Outlook for Windows / Outlook.com Web**, and **Outlook for Mac/iOS/Android**.

### Risk Breakdown
1. **Table Layouts (`Low-Medium Risk`):**
   - **Windows Word Engine (`POTENTIAL RISK`):** Outlook Desktop relies heavily on `<!--[if mso]>` ghost tables (`width="600"`, `width="220"`/`300"`, `width="188"` x3, `width="212"` x2) because it ignores CSS `max-width` on `<div>`/`<table>` and ignores `display: inline-block` column wrapping. All multi-column blocks in `index.html` have explicit MSO ghost tables.
   - `POTENTIAL RISK` on `border-collapse: separate;`: Used for `border-radius` in modern clients; Outlook Desktop can occasionally add `1px–2px` spacing artifacts around nested tables when `border-collapse: separate` is combined with outer borders.
2. **Inline CSS (`Medium POTENTIAL RISK`):**
   - Outlook Desktop ignores CSS `calc()`, `box-sizing: border-box`, `border-radius`, `box-shadow`, `linear-gradient()`, `rgba()`, `min-height`, and `max-width` on block containers.
   - Solid `bgcolor` fallback attributes (`#EEF2F7`, `#FFFFFF`, `#0B1528`, `#0F1E3A`, `#0B172F`, `#F4F8FF`, `#F8FAFC`, `#2563EB`) are present so colors do not turn transparent.
   - `POTENTIAL RISK`: Because `min-height` (`40px` on `<h3>`, `57px` on `<p>`) is ignored by Windows Outlook, desktop card alignment in Outlook relies on the 3 cards having identical line counts (4 lines of body text, 2-line headings). Font metric differences in Outlook's fallback font could reintroduce a 1-line height mismatch on Card 3.
3. **Image Loading (`Medium POTENTIAL RISK`):**
   - **Default Image Blocking:** Outlook Desktop blocks external images by default until the recipient clicks *"Download Pictures"*.
   - **Mitigation Implemented:** All 5 images have descriptive `alt` text, explicit contrast colors (`#E2E8F0` / `#1E293B`), dark background fallbacks (`#162B54` / `#0F1E3A`), and explicit HTML `width` attributes (`554`, `212`, `174`) so Outlook does not render unconstrained full-size (`1120px` / `600px`) images upon download.
   - **DPI Scaling:** `<o:PixelsPerInch>96</o:PixelsPerInch>` is included in `<head>` to prevent 120/144 DPI Windows scaling from enlarging image widths past `600px`.
4. **Buttons (`Low-Medium Risk`):**
   - **Primary CTA (`Launch Live Sandbox →`):** Uses `<!--[if mso]><v:roundrect ...>` (`244px x 48px`, `#2563EB` fill, `#60A5FA` stroke) while `<!--[if !mso]><!-- -->` hides the modern table/anchor gradient button from Outlook Desktop.
   - **Secondary / Community / Footer Pill Buttons (`POTENTIAL RISK`):** Outlook Desktop ignores vertical `padding` on inline `<a>` elements (`Read the engineering brief →`, `Join Developer Forum`, `Subscribe a Teammate`, and footer social pills). In Outlook Desktop, button backgrounds/borders on `<a>` collapse to text line height unless wrapped in padded `<td>` cells (`padding: 5px 6px` wraps the Community `<a>`, so Community buttons render as underlined/text links inside white/light-blue cells rather than `39px`-tall pill buttons in classic Outlook).
5. **Font Rendering (`Medium POTENTIAL RISK`):**
   - Outlook Desktop ignores `-apple-system`, `BlinkMacSystemFont`, and `'Segoe UI'` inside certain inline stacks when `font-family` isn't repeated on every nested `<td>`/`<h1>`/`<a>`, occasionally falling back to **Times New Roman** on elements that don't explicitly inherit `font-family` from `<body>` (`<table>` elements in Word's engine reset font inheritance!).
   - `POTENTIAL RISK`: Currently `font-family` is declared on `<body>`, `<h1>`, and the MSO logo/VML elements, **not repeated on every `<p>`, `<h2>`, `<h3>`, and `<a>`**. Classic Windows Outlook may render body text in Times New Roman instead of Arial/Segoe UI. (Adding `font-family: 'Segoe UI', Arial, sans-serif;` per text element or `<![if mso]>` inline stack would eliminate this, though kept light here.)
6. **Width Handling (`Low Risk`):**
   - Wrapped inside `<!--[if mso]><table width="600">...` so Windows Outlook locks cleanly at `600px` centered rather than expanding `100%` across the reading pane.
   - **New Outlook / Outlook.com:** Uses modern web rendering (Edge/WebView2), supports `max-width` and `calc()`, and renders consistently with Chromium results.
7. **Unsupported CSS Features (`Medium Risk`):**
   - Ignored in Windows Word engine: `linear-gradient()`, `border-radius`, `box-shadow`, `rgba()`, `calc()`, `min-height`, `max-width`, `box-sizing`.
   - `POTENTIAL RISK` on `rgba()` declarations: On `#0B172F` telemetry bar (`background-color: #0B172F; background-color: rgba(9, 19, 38, 0.55);`) and Hero pill (`background-color: #163060; background-color: rgba(...)`), Windows Outlook uses the earlier hex fallback cleanly, though older Outlook 2013 occasionally drops the entire declaration if a later value in the same property fails parsing.

---

## 4. Apple Mail Assessment (`NOT TESTED`)

Covers **Apple Mail on macOS** and **iOS / iPadOS Mail** (WebKit rendering engine).

### Risk Breakdown
1. **Table Layouts (`Very Low Risk`):**
   - WebKit renders `role="presentation"` nested tables cleanly and respects `table-layout: fixed` and `border-collapse: separate`.
2. **Inline CSS (`Very Low Risk`):**
   - Full support for inline `linear-gradient()`, `border-radius`, `box-shadow`, `rgba()`, `box-sizing: border-box`, and `min-height`.
3. **Image Loading (`Low Risk`):**
   - Mail Privacy Protection (MPP) pre-fetches images via Apple proxy; Unsplash URLs load reliably with crisp `2x` pixel density (`w=1120` displayed at `<= 554px`, `w=600` displayed at `<= 298px`).
4. **Buttons (`Very Low Risk`):**
   - Renders the rounded gradient primary CTA, outlined secondary button, full-width stacked mobile Community buttons, and footer social pills cleanly with full clickable hit areas.
5. **Font Rendering (`Low Risk`):**
   - Renders native **SF Pro** (`-apple-system` / `BlinkMacSystemFont`) crisply across macOS and iOS.
   - `<meta name="x-apple-disable-message-reformatting" content="">` and `<meta name="format-detection" content="telephone=no,address=no,email=no,date=no,url=no">` prevent iOS Mail from shrinking layout scale or turning the street address/phone number (`+1 (415) 555-0194`) into bright blue underlined links.
6. **Width Handling (`Low Risk`):**
   - WebKit evaluates CSS `calc((460px - 100%) * 460)` and `calc((500px - 100%) * 500)` natively: iOS Mail (`375px–430px`) stacks Featured Release, Content Cards, and Community buttons full-width cleanly; iPad / macOS Apple Mail (`>= 600px`) shows the 2-column and 3-column desktop grid.
   - `POTENTIAL RISK`: On iOS Mail preview panes between `500px` and `590px` (e.g., iPad Split View), the `500px` inner threshold sits near the transition boundary, though cards remain balanced side-by-side down to `500px` inner width (`~550px` viewport).
7. **Unsupported CSS Features (`Low Risk`):**
   - **Dark Mode (`POTENTIAL RISK`):** `<meta name="color-scheme" content="light">` requests light rendering, which macOS/iOS Apple Mail usually honors when no `@media (prefers-color-scheme: dark)` block is present; however, future OS updates or third-party mail apps on iOS can still apply automatic color inversion.

---

## 5. Cross-Client Feature Compatibility Matrix (`POTENTIAL RISK` Reference)

| Feature in `index.html` | Gmail (`NOT TESTED`) | Classic Outlook Win (`NOT TESTED`) | Outlook.com / New Outlook (`NOT TESTED`) | Apple Mail (`NOT TESTED`) |
| --- | --- | --- | --- | --- |
| Table-based `600px` layout & MSO ghost tables | Supported | Supported (via `<!--[if mso]>`) | Supported | Supported |
| Inline `calc()` Fab Four stacking (no `@media`) | `POTENTIAL RISK` (likely stripped → desktop ratios on mobile) | Ignored (uses ghost tables) | Supported | Supported |
| CSS `linear-gradient()` backgrounds | Partial (supported on Gmail Web, stripped in some IMAP/GANGA views; hex fallback used) | Ignored (uses `bgcolor` hex fallback) | Supported | Supported |
| `border-radius` & `box-shadow` | `border-radius` supported; `box-shadow` often stripped | Ignored (square corners; VML `<v:roundrect>` preserves CTA rounding) | Supported | Supported |
| `min-height` card equalization | Supported in Gmail Web/App | Ignored (relies on matched copy lines) | Supported | Supported |
| `<v:roundrect>` VML primary CTA | Hidden via `<!--[if mso]>` | Supported | Hidden via `<!--[if mso]>` | Hidden via `<!--[if mso]>` |
| System `font-family` inheritance in tables | Supported | `POTENTIAL RISK` (table cells may revert to Times New Roman unless `font-family` repeated) | Supported | Supported |

---

## 6. Recommended Pre-Send Client Verification Checklist (Manual / Litmus / Email on Acid)

1. Send a test blast through an ESP (e.g., Mailgun, Postmark, SendGrid) or preview tool (Litmus / Email on Acid) to:
   - **Gmail Web (Chrome)**, **Gmail Android**, and **Gmail iOS** — inspect whether Gmail strips `calc()` on mobile (`375px`) and confirm whether 3-column mobile shrinkage is acceptable without `@media` queries.
   - **Outlook 2019 / 365 (Windows)** — check whether body `<p>`/`<h2>`/`<h3>` elements revert to Times New Roman (if so, add inline `font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;` directly onto text tags) and verify VML button alignment and blocked-image `alt` visibility.
   - **Apple Mail (macOS & iOS)** — verify dark/light mode appearance, `x-apple-disable-message-reformatting`, and crispness of all 5 Unsplash images.
