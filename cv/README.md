# CV source

`build_cv.py` generates the repository-root `CV.pdf` linked from the homepage.
The content follows `index.html`; update both when education, publications,
research interests, or appointments change.

Requirements: Python 3, ReportLab, and the macOS Times New Roman / Arial fonts
in `/System/Library/Fonts/Supplemental` (adjust `FONT_DIR` on other platforms).

```sh
python3 -m pip install reportlab
python3 cv/build_cv.py
```

The PDF uses embedded fonts and clickable profile, and advisor
links. After editing, check that it remains one page and render it for layout
review before replacing the published version.

## Abstract sources

- DemoFoundry: https://arxiv.org/abs/2611.34671 (equal contribution per https://robbinw.github.io/DemoFoundry-Web/)
- PAct: https://arxiv.org/abs/2602.14965
- GAT-Grasp: https://arxiv.org/abs/2503.06227
- ZAP: https://link.springer.com/chapter/10.1007/978-3-032-37464-6_8

Summaries describe each paper, not an unverified individual contribution.
GPAs were provided by the author: M.Phil. 3.5/4.0; B.E. 3.69/4.0.
