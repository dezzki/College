#!/usr/bin/env python3
"""Assemble the 4-hour high-yield study guide."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "focus"
SHELL = ROOT / "src" / "focus_shell.html"
OUT = ROOT / "ML_HighYield_4H.html"

ORDER = [
    "00_overview.html",
    "01_plan.html",
    "02_slr.html",
    "03_logistic.html",
    "04_nb.html",
    "05_tree.html",
    "06_knn.html",
    "07_svm.html",
    "08_pca.html",
    "09_kmeans.html",
    "10_hier.html",
    "11_metrics.html",
    "12_final.html",
]

REQUIRED_IDS = [
    "overview", "plan", "slr", "logistic", "nb", "tree", "knn",
    "svm", "pca", "kmeans", "hier", "metrics", "final",
]


def main() -> int:
    if not SHELL.exists():
        print(f"ERROR: missing {SHELL}. Run tools/make_focus_shell.py first.", file=sys.stderr)
        return 1
    shell = SHELL.read_text(encoding="utf-8")
    if "<!--CONTENT-->" not in shell:
        print("ERROR: focus_shell.html has no <!--CONTENT--> marker", file=sys.stderr)
        return 1

    parts = []
    for name in ORDER:
        path = SRC / name
        if not path.exists():
            print(f"ERROR: missing {path}", file=sys.stderr)
            return 1
        parts.append(path.read_text(encoding="utf-8").strip())

    html = shell.replace("<!--CONTENT-->", "\n\n".join(parts))

    for sid in REQUIRED_IDS:
        n = len(re.findall(rf'id="{re.escape(sid)}"', html))
        if n != 1:
            print(f"WARN: id {sid!r} appears {n} times", file=sys.stderr)
    if html.count("<section") != html.count("</section>"):
        print("ERROR: unbalanced <section> tags", file=sys.stderr)
        return 1
    if html.count("<details") != html.count("</details>"):
        print("ERROR: unbalanced <details> tags", file=sys.stderr)
        return 1

    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT} ({len(html):,} chars, {html.count('<section class=\"chapter\"')} chapters, "
          f"{html.count('<details')} Q&A blocks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
