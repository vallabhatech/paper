# Deepfake video detection paper

Latest results: **22 December 2026**, official FF++ c23, 4,999 videos / 49,990 frames; 699 held-out videos.

- [IEEE manuscript](main.pdf) and [source](main.tex).
- [Anonymous Springer manuscript](Springer_Nature_LaTeX_Template/sn-article.pdf) and [source](Springer_Nature_LaTeX_Template/sn-article.tex).
- [Complete latest export and evidence notes](experiments/ffpp-c23-full-20261222/README.md).
- [Earlier 440-video pilot](experiments/ffpp-c23-pilot/), preserved for provenance; its metrics do not describe the latest run.

Both models achieve 86.55% video accuracy. Xception: AUC 0.9229, F1 0.9170. Xception + CBAM: AUC 0.9204, F1 0.9173. Paired bootstrap difference intervals include zero. Only one training seed is available for the latest run.

Build with `latexmk -pdf main.tex`, then `cd Springer_Nature_LaTeX_Template && latexmk -pdf sn-article.tex`. From the repository root run `python3 scripts/check_springer_pdf.py`. GitHub Actions rebuilds and publishes both PDFs on source changes.
