---
name: ui-anti-slop
description: >-
  Audit existing frontend code or enforce build-time design guardrails against 20
  common AI-generated UI clichés ("AI slop") including purple-to-blue gradients,
  gradient hero text, pill badges above headlines, three icon boxes in a row,
  heading emojis, colored left-border cards, glassmorphism, untouched shadcn
  components, excessive Lucide icons, Inter or Space Grotesk + Instrument Serif
  pairings, italic serif accent words, em dashes, buzzwords, scroll fade-ins,
  cursor-following lines, hover-fade buttons, low-contrast dark mode,
  inconsistent spacing, and grain textures. Invoke via /ui-anti-slop or when
  reviewing or building web UIs.
---

# UI Anti-Slop Audit & Design Guardrail

Use this skill in two modes:
- **Audit Mode** (`/ui-anti-slop [path]`): Scan existing HTML, CSS, JS/TS/JSX/TSX, Vue/Svelte, or Markdown files to detect and report the 20 UI/copy clichés with file and line citations.
- **Build Mode**: Enforce these rules proactively before and after writing UI markup, stylesheets, components, or marketing copy so none of the 20 clichés slip into the implementation.

---

## Step 1: Run the Deterministic Scanner (Audit Mode)

Run the bundled Python scanner (standard library only, zero external dependencies) from the workspace root or pass a target file/directory:

```powershell
python .agents/skills/ui-anti-slop/scripts/scan_anti_slop.py .
```

Optional flags:
- `--path <file_or_dir>` or positional path to scope the scan (defaults to `.`).
- `--strict` to exit with code `1` whenever any static check triggers (useful for CI or pre-handoff gates).
- `--json` to emit machine-readable JSON findings.

---

## Step 2: Inspect Visual & Semantic Patterns Manually

Static regex checks catch syntax signals, not design intent. Inspect the rendered UI or source code directly for patterns requiring judgment, referencing [references/checklist.md](./references/checklist.md):

1. **Structural Layout Clichés**
   - Pill/chip badge sitting directly above the hero `<h1>`.
   - Three identical icon-in-a-box feature cards in a row (`grid-cols-3` + icon tile + heading + 2-line blurb).
   - Colored left-border accent stripes on cards/callouts (`border-l-4` / `border-left`).
2. **Surface, Color & Contrast**
   - Purple-to-blue linear gradients, gradient hero headline fills, frosted glassmorphism (`backdrop-blur` + translucent tint), and SVG/CSS noise grain overlays.
   - Low-contrast dark mode (muted slate/zinc text on near-black backgrounds falling below WCAG AA `4.5:1` body / `3:1` large text contrast).
3. **Components & Iconography**
   - Untouched default `shadcn` (`shadcn/ui`) primitives using stock neutral tokens without deliberate product styling or custom proportions.
   - `lucide-react` / `lucide` icons attached reflexively to every button, badge, heading, and list row.
4. **Typography & Copywriting**
   - Defaulting to `Inter` everywhere or the `Space Grotesk` + `Instrument Serif` headline pairing.
   - Mid-headline italic serif accent words (`<em>` / `<i>` styled in italic serif inside a sans heading).
   - Emojis inside `<h1>`–`<h6>` or Markdown `#` headings.
   - Overuse of em dashes (`—` / `&mdash;`) and hollow buzzwords (*seamless*, *unlock*, *elevate*, *supercharge*, *revolutionary*, *game-changing*, *next-generation*, *empower*, *cutting-edge*, *effortlessly*).
5. **Motion, Interaction & Rhythm**
   - Scroll-triggered fade-in animations (`whileInView`, `IntersectionObserver`, AOS `fade-up`).
   - Cursor-following lines, trailing beams, or pointer-tracking spotlights.
   - Hover-fade buttons (`hover:opacity-80`) instead of intentional background, border, or contrast transitions.
   - Inconsistent spacing (arbitrary mixing of unrelated padding/margin/gap steps instead of a consistent scale).

---

## Step 3: Report Findings & Concrete Fixes

Present findings grouped cleanly by severity and category:

1. **Automated Scan Summary** — Exact file paths, line numbers, matched rule IDs, and counts reported by [scan_anti_slop.py](./scripts/scan_anti_slop.py).
2. **Manual Design & Copy Review** — Verified observations for judgment-based checks (`PASS`, `FLAGGED`, or `NOT APPLICABLE` for the project type).
3. **Actionable Replacements** — Use the domain-appropriate alternatives in [references/checklist.md](./references/checklist.md). Do not swap one generic template trope for another.

If the user asks to remediate findings, apply the edits directly, re-run `scan_anti_slop.py`, and confirm the updated output in the browser when a live preview is active.
