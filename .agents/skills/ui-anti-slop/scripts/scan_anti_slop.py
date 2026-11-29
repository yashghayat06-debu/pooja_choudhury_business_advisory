#!/usr/bin/env python3
"""Static detector for the 20 UI/copy anti-slop patterns."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

TARGET_EXTENSIONS = {
    ".html",
    ".htm",
    ".css",
    ".scss",
    ".sass",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".vue",
    ".svelte",
    ".md",
    ".mdx",
}

SKIP_DIRS = {
    "node_modules",
    ".git",
    ".next",
    "dist",
    "build",
    "out",
    ".agents",
    ".agent",
    "reports",
    "screenshots",
}

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F900-\U0001F9FF"
    "\U0001FA70-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]+"
)

BUZZWORD_RE = re.compile(
    r"\b("
    r"seamless(?:ly)?|revolutionary|game[- ]changing|unlock(?:ing)?|elevate|"
    r"supercharge|next[- ]gen(?:eration)?|empower(?:ing)?|cutting[- ]edge|"
    r"transformative|effortless(?:ly)?|unleash(?:ing)?|synergy|disruptive"
    r")\b",
    re.IGNORECASE,
)

HEADING_BLOCK_RE = re.compile(r"<h([1-6])\b[^>]*>([\s\S]*?)</h\1>", re.IGNORECASE)


@dataclass
class Finding:
    rule_id: str
    category: str
    file: str
    line: int
    message: str
    snippet: str


def iter_source_files(target: Path) -> Iterable[Path]:
    if target.is_file():
        if target.suffix.lower() in TARGET_EXTENSIONS:
            yield target
        return

    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fname in sorted(files):
            p = Path(root) / fname
            if p.suffix.lower() in TARGET_EXTENSIONS:
                yield p


def line_number_at(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def check_file(path: Path, display_root: Path) -> list[Finding]:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []

    rel = str(path.relative_to(display_root)) if path != display_root else path.name
    lines = text.splitlines()
    findings: list[Finding] = []

    def add(rule_id: str, category: str, line_no: int, message: str, raw_line: str) -> None:
        findings.append(
            Finding(
                rule_id=rule_id,
                category=category,
                file=rel,
                line=line_no,
                message=message,
                snippet=re.sub(r"\s+", " ", raw_line).strip()[:140],
            )
        )

    em_dash_count = 0
    lucide_count = 0
    spacing_values: list[str] = []

    # Multi-line HTML heading checks (emojis + italic accent words inside <h1>-<h6>)
    for m in HEADING_BLOCK_RE.finditer(text):
        h_line = line_number_at(text, m.start())
        inner = m.group(2)
        if EMOJI_RE.search(inner):
            add("emoji-in-heading", "Typography", h_line, "Emoji used inside HTML heading", m.group(0))
        if re.search(r"<(em|i)\b|font-style\s*:\s*italic|\bitalic\b", inner, re.IGNORECASE):
            add("italic-serif-accent", "Typography", h_line, "Italic accent markup inside heading", m.group(0))

    # Multi-line heuristic: pill badge directly above <h1>
    for m in re.finditer(r"(<(span|div)\b[^>]*(rounded-full|999px|badge)[^>]*>[\s\S]{1,120}</\2>)\s*(?:<!--[\s\S]*?-->\s*|<[^>]*>\s*){0,4}<h1\b", text, re.IGNORECASE):
        b_line = line_number_at(text, m.start())
        add("badge-above-headline", "Layout", b_line, "Pill/badge element immediately precedes hero <h1>", m.group(1))

    for idx, line in enumerate(lines, 1):
        low = line.lower()

        # 1. Purple-to-blue gradients
        if (
            re.search(r"linear-gradient\([^)]*(purple|violet|indigo|#7c3aed|#8b5cf6|#6366f1|#a855f7)[^)]*(blue|cyan|#2563eb|#3b82f6|#1d4ed8|#06b6d4)", low)
            or (re.search(r"\bfrom-(purple|violet|indigo)-\d+", low) and re.search(r"\b(via|to)-(blue|cyan|sky)-\d+", low))
        ):
            add("purple-blue-gradient", "Visual", idx, "Purple-to-blue gradient detected", line)

        # 2. Gradient hero text
        if re.search(r"(background-clip\s*:\s*text|-webkit-background-clip\s*:\s*text|-webkit-text-fill-color\s*:\s*transparent|\bbg-clip-text\b)", low):
            add("gradient-hero-text", "Typography", idx, "Gradient clipped text detected", line)

        # 5. Emojis in Markdown headings
        if re.match(r"^\s*#{1,6}\s+", line) and EMOJI_RE.search(line):
            add("emoji-in-heading", "Typography", idx, "Emoji used inside Markdown heading", line)

        # 6. Coloured left-border cards
        if re.search(r"(border-left\s*:|border-l-[248]\b|border-l-\[\d+px\])", low):
            add("colored-left-border", "Visual", idx, "Left accent border pattern detected", line)

        # 7. Glassmorphism
        if re.search(r"(backdrop-filter\s*:\s*blur|backdrop-blur-)", low):
            add("glassmorphism", "Visual", idx, "Glassmorphism blur filter detected", line)

        # 8. Untouched shadcn/ui imports (covers 'shaden' spelling too)
        if re.search(r"@/components/ui/|components/ui/(card|badge|button)|shadcn|shaden", low):
            add("untouched-shadcn", "Components", idx, "Default shadcn/ui component path/reference — verify bespoke customization", line)

        # 9. Lucide icons
        if "lucide" in low:
            lucide_count += 1
            if lucide_count == 1 or "lucide-react" in low:
                add("lucide-icons", "Components", idx, "Lucide icon import/usage detected — ensure icons are purposeful, not filler", line)

        # 10 & 11. Inter font / Space Grotesk + Instrument Serif
        if re.search(r"(['\"]inter['\"]|font-inter|fonts\.googleapis\.com[^\"']*inter)", low):
            add("inter-font", "Typography", idx, "Inter font reference detected", line)
        if re.search(r"space\s*grotesk", low) and re.search(r"instrument\s*serif", text, re.IGNORECASE):
            add("space-grotesk-instrument-serif", "Typography", idx, "Space Grotesk + Instrument Serif cliché pairing detected", line)

        # 13. Em dashes count
        em_hits = line.count("—") + len(re.findall(r"&mdash;|&#8212;", low))
        if em_hits:
            em_dash_count += em_hits

        # 14. Generic buzzwords (report all matches on line)
        for bw in BUZZWORD_RE.finditer(line):
            add("generic-buzzword", "Copywriting", idx, f"Generic buzzword '{bw.group(1)}' detected", line)

        # 15. Sections fading in on scroll
        if re.search(r"\b(whileInView|IntersectionObserver|data-aos)\b", line):
            add("scroll-fade-in", "Motion", idx, "Scroll-triggered fade/reveal animation detected", line)

        # 16. Cursor-following line
        if re.search(r"\b(onMouseMove|onPointerMove|mousemove|pointermove)\b", line) and re.search(r"(line|cursor|beam|trail|spotlight|clientx|clienty)", low):
            add("cursor-following-line", "Motion", idx, "Cursor-tracking line/spotlight handler detected", line)

        # 17. Buttons that fade on hover
        if re.search(r"hover:opacity-\d+", low) or (":hover" in low and "opacity" in low):
            add("hover-fade-button", "Motion", idx, "Opacity fade on hover detected", line)

        # 20. Grain texture
        if re.search(r"(feturbulence|fractalnoise|noise-overlay|grain-overlay|bg-noise)", low):
            add("grain-texture", "Visual", idx, "Grain/noise texture filter detected", line)

        # Collect px spacing tokens for rhythm variance inspection
        for sp in re.findall(r"(?:padding|margin|gap)[^:;\"']*:\s*([^;\"']+)", low):
            for px in re.findall(r"(\d+)px", sp):
                if int(px) > 1:
                    spacing_values.append(px)

    if em_dash_count >= 3:
        add("em-dash-overuse", "Copywriting", 1, f"High em-dash frequency ({em_dash_count} occurrences in file)", lines[0] if lines else "")

    unique_px = sorted({int(v) for v in spacing_values})
    off_grid = [v for v in unique_px if v % 4 != 0 and v not in (1, 2, 3, 6, 10, 14, 18, 22, 26, 30)]
    if len(off_grid) >= 5:
        add("inconsistent-spacing", "Spacing", 1, f"Many off-scale pixel spacing values detected: {off_grid[:10]}", "")

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan frontend files for AI-slop UI patterns.")
    parser.add_argument("path", nargs="?", default=".", help="Target file or directory (default: current directory)")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if any findings are detected")
    parser.add_argument("--json", action="store_true", help="Output findings as JSON")
    args = parser.parse_args()

    target = Path(args.path).resolve()
    display_root = target.parent if target.is_file() else target

    all_findings: list[Finding] = []
    files_scanned = 0
    for fpath in iter_source_files(target):
        files_scanned += 1
        all_findings.extend(check_file(fpath, display_root))

    if args.json:
        print(
            json.dumps(
                {
                    "target": str(target),
                    "files_scanned": files_scanned,
                    "total_findings": len(all_findings),
                    "findings": [asdict(f) for f in all_findings],
                },
                indent=2,
            )
        )
    else:
        print(f"UI Anti-Slop Scan | Target: {target}")
        print(f"Files scanned: {files_scanned} | Automated findings: {len(all_findings)}")
        if all_findings:
            counts = Counter(f.rule_id for f in all_findings)
            print("\nRule breakdown:")
            for rule, count in counts.most_common():
                print(f"  - {rule}: {count}")
            print("\nDetailed findings:")
            for f in all_findings:
                print(f"  [{f.category}] {f.file}:{f.line} ({f.rule_id}) -> {f.message}")
                if f.snippet:
                    print(f"      {f.snippet}")
        else:
            print("No automated anti-slop patterns detected. Complete manual visual/contrast checks in references/checklist.md.")

    return 1 if (args.strict and all_findings) else 0


if __name__ == "__main__":
    sys.exit(main())
