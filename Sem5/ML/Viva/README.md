# ML Viva — Study Sprints

Two offline study apps, same engine, different scope.

| File | Scope | Length |
|---|---|---|
| `ML_Viva_Study_Guide.html` / `.pdf` | Full DSC-17 syllabus: 5 units, 11 practicals, worked PYQs, 60-question viva bank | 5 hours · 74 pp |
| `ML_HighYield_4H.html` / `.pdf` | 10 highest-priority topics only, with worked numerics and viva answers | 4 hours · 41 pp |

## How to use
1. Open the HTML in any browser — fully offline, no internet.
2. Press **Start** on the session timer; the app follows the built-in schedule and beeps at each block.
3. Tick chapters in the sidebar; progress persists in your browser.
4. **Print / Save PDF** (or Ctrl/Cmd+P) produces a clean printable copy.

The 4-hour file covers: simple linear regression, logistic regression, Naïve Bayes, decision tree, k-NN, SVM, PCA, k-means, hierarchical clustering, and classification metrics — in a 16-block route with four breaks.

## Rebuild
```bash
# full guide
python3 tools/build.py && ./tools/build_pdf.sh

# high-yield 4-hour guide
python3 tools/make_focus_shell.py
python3 tools/build_focus.py
./tools/build_pdf.sh ML_HighYield_4H
```

## Source of truth
- `guidelines.pdf` — DU DSC-17 syllabus (5 units, 11 practicals, prescribed books).
- `src/` — editable fragments; `src/focus/` — the 10-topic guide.
- `Books/` — legally free ISLP 2023 and Bishop PRML; paid titles linked in `Books/README.md`.
