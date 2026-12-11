#!/usr/bin/env python3
"""Derive the 4-hour high-yield shell from the full 5-hour shell.

One-time (idempotent) transform: changes the session length, block schedule,
navigation, labels and cover text, but keeps the entire CSS/JS engine.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "shell.html"
OUT = ROOT / "src" / "focus_shell.html"

OLD_NAV = '''    <div class="nav-group">
      <a href="#overview">Overview</a>
      <a href="#plan">5-Hour Plan</a>
      <a href="#u1">Unit 1 · Introduction</a>
      <a href="#u2">Unit 2 · Preprocessing</a>
      <a href="#u3">Unit 3 · Regression</a>
      <a href="#u4a">Unit 4A · Trees/Bayes/Logistic/kNN</a>
      <a href="#u4b">Unit 4B · ANN/SVM/Metrics</a>
      <a href="#u5">Unit 5 · Clustering</a>
      <a href="#numericals">Worked Numericals</a>
      <a href="#practicals">Practicals</a>
      <a href="#vivabank">Viva Bank</a>
      <a href="#formulas">Formula Sheet</a>
      <a href="#finalhour">Final Hour</a>
    </div>'''

NEW_NAV = '''    <div class="nav-group">
      <a href="#overview">Overview</a>
      <a href="#plan">4-Hour Route</a>
      <a href="#slr">1 · Simple Linear Regression</a>
      <a href="#logistic">2 · Logistic Regression</a>
      <a href="#nb">3 · Naïve Bayes</a>
      <a href="#tree">4 · Decision Tree</a>
      <a href="#knn">5 · k-NN</a>
      <a href="#svm">6 · SVM</a>
      <a href="#pca">7 · PCA</a>
      <a href="#kmeans">8 · K-means</a>
      <a href="#hier">9 · Hierarchical Clustering</a>
      <a href="#metrics">10 · Classification Metrics</a>
      <a href="#final">Final Recall</a>
    </div>'''

NEW_BLOCKS = '''  var SESSION_SECONDS = 4 * 60 * 60;
  var BLOCKS = [
    { start: 0,   end: 10,  title: 'Setup + baseline dump',              type: 'setup' },
    { start: 10,  end: 30,  title: '1 — Simple Linear Regression',       type: 'study' },
    { start: 30,  end: 50,  title: '2 — Logistic Regression',            type: 'study' },
    { start: 50,  end: 54,  title: 'Break',                              type: 'break' },
    { start: 54,  end: 74,  title: '3 — Naïve Bayes',                    type: 'study' },
    { start: 74,  end: 94,  title: '4 — Decision Tree',                  type: 'study' },
    { start: 94,  end: 98,  title: 'Break',                              type: 'break' },
    { start: 98,  end: 116, title: '5 — k-Nearest Neighbours',          type: 'study' },
    { start: 116, end: 140, title: '6 — Support Vector Machine',         type: 'study' },
    { start: 140, end: 146, title: 'Break',                              type: 'break' },
    { start: 146, end: 166, title: '7 — Principal Component Analysis',   type: 'study' },
    { start: 166, end: 186, title: '8 — K-means Clustering',             type: 'study' },
    { start: 186, end: 190, title: 'Break',                              type: 'break' },
    { start: 190, end: 210, title: '9 — Hierarchical Clustering',        type: 'study' },
    { start: 210, end: 232, title: '10 — Classification Metrics',        type: 'study' },
    { start: 232, end: 240, title: 'Final recall + cheat sheet',         type: 'study' }
  ].map(function (b) {
    return {
      start: b.start,
      end: b.end,
      title: b.title,
      type: b.type,
      minutes: b.end - b.start,
      seconds: (b.end - b.start) * 60
    };
  });'''

REPLACEMENTS = [
    ("<title>ML · Viva Sprint — DSC-17</title>",
     "<title>ML · High-Yield 4-Hour Sprint — DSC-17</title>"),
    ('<p class="cover-subtitle">5-Hour Viva Sprint</p>',
     '<p class="cover-subtitle">4-Hour High-Yield Sprint</p>'),
    ('<p class="cover-desc">Complete syllabus · worked numerics · viva bank</p>',
     '<p class="cover-desc">10 highest-priority topics · worked numerics · viva answers</p>'),
    ('<div class="brand-sub">DSC-17 · 5-hour run</div>',
     '<div class="brand-sub">DSC-17 · 4-hour high-yield</div>'),
    ('<span class="progress-label">Sprint progress</span>',
     '<span class="progress-label">Route progress</span>'),
    ("toast('Session reset — 5 hours on the clock');",
     "toast('Session reset — 4 hours on the clock');"),
    ("toast('Sprint complete — all 14 blocks done');",
     "toast('Route complete — all 16 blocks done');"),
    ("toast('5-hour session complete');",
     "toast('4-hour session complete');"),
    ('<h1 class="cover-title-main">Machine Learning — DSC-17</h1>',
     '<h1 class="cover-title-main">Machine Learning — High-Yield 10</h1>'),
    ('<h1>Machine Learning — DSC-17</h1>',
     '<h1>Machine Learning — High-Yield 10</h1>'),
    ('<span>0h</span><span>1h</span><span>2h</span><span>3h</span><span>4h</span><span>5h</span>',
     '<span>0h</span><span>1h</span><span>2h</span><span>3h</span><span>4h</span>'),
]


def main() -> int:
    if not SRC.exists():
        print(f"ERROR: missing {SRC}", file=sys.stderr)
        return 1
    html = SRC.read_text(encoding="utf-8")

    if OLD_NAV not in html:
        print("ERROR: nav block not found (shell changed?)", file=sys.stderr)
        return 1
    html = html.replace(OLD_NAV, NEW_NAV)

    # Replace the whole constants + BLOCKS region.
    pattern = re.compile(
        r"  var SESSION_SECONDS = 5 \* 60 \* 60;\n  var BLOCKS = \[.*?\n  \]\.map\(function \(b\) \{.*?\n  \}\);",
        re.S,
    )
    html, n = pattern.subn(NEW_BLOCKS, html, count=1)
    if n != 1:
        print("ERROR: BLOCKS region not found", file=sys.stderr)
        return 1

    for old, new in REPLACEMENTS:
        if old not in html:
            print(f"ERROR: missing label: {old[:60]!r}", file=sys.stderr)
            return 1
        html = html.replace(old, new)

    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT} ({len(html):,} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
