#!/usr/bin/env python3
"""Assemble the ML Viva study guide from src fragments.

Usage: python3 tools/build.py
Output: ML_Viva_Study_Guide.html
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "ML_Viva_Study_Guide.html"

ORDER = [
    "00_overview.html",
    "01_plan.html",
    "02_u1.html",
    "03_u2.html",
    "04_u3.html",
    "05_u4a.html",
    "06_u4b.html",
    "07_u5.html",
    "08_numericals.html",
    "practicals.html",
    "vivabank.html",
    "09_formulas.html",
    "10_finalhour.html",
]

REQUIRED_IDS = [
    "overview", "plan", "u1", "u2", "u3", "u4a", "u4b", "u5",
    "numericals", "practicals", "vivabank", "formulas", "finalhour",
]


def main() -> int:
    shell_path = SRC / "shell.html"
    if not shell_path.exists():
        print(f"ERROR: missing {shell_path}", file=sys.stderr)
        return 1

    shell = shell_path.read_text(encoding="utf-8")
    if "<!--CONTENT-->" not in shell:
        print("ERROR: shell.html has no <!--CONTENT--> marker", file=sys.stderr)
        return 1

    parts = []
    for name in ORDER:
        path = SRC / name
        if not path.exists():
            print(f"ERROR: missing {path}", file=sys.stderr)
            return 1
        parts.append(path.read_text(encoding="utf-8").strip())

    content = "\n\n".join(parts)
    html = shell.replace("<!--CONTENT-->", content)

    # Basic structural checks
    for sid in REQUIRED_IDS:
        n = len(re.findall(rf'id="{re.escape(sid)}"', html))
        if n != 1:
            print(f"WARN: id {sid!r} appears {n} times (expected 1)", file=sys.stderr)
    if html.count("<section") != html.count("</section>"):
        print("ERROR: unbalanced <section> tags", file=sys.stderr)
        return 1
    if html.count("<details") != html.count("</details>"):
        print("ERROR: unbalanced <details> tags", file=sys.stderr)
        return 1

    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT} ({len(html):,} chars, {html.count('<section'):,} sections, "
          f"{html.count('<details'):,} Q&A blocks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
