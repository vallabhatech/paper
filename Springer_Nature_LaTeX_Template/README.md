# ICHCSC 2027 anonymous Springer manuscript

- `sn-article.tex`: complete, standalone manuscript source in the Springer Nature class linked by the conference.
- `sn-article.pdf`: anonymous review PDF. Upload this file to CMT, not the root IEEE PDF.
- `sn-bibliography.bib`: the paper's bibliography; sample references have been replaced.
- `figures/full-20261222/`: all six figures from the latest export, copied here so the folder builds independently.
- `figures/gradcam_heatmaps.png`: historical pilot image, no longer included in the current manuscript.

The title is preserved and the abstract now reports the 4,999-video FF++ c23 run from 22 December 2026 (699 held-out videos), with single-seed limitations. It does not claim a consistent attention benefit or completed external generalization tests. Author names, affiliations and identifying repository links are omitted from the review PDF. Add all authors separately in CMT.

## Build

From this folder, run:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error sn-article.tex
```

Install LaTeX, latexmk, the recommended fonts, Latin Modern and TikZ. Run `python3 scripts/check_springer_pdf.py` from the repository root after compiling (requires Poppler).

## Automatic PDF updates

The `Build research paper` GitHub Actions workflow builds both the original IEEE paper and this Springer manuscript on source/figure changes, pull requests and manual dispatch. On `main`, a successful build commits both PDFs back in one bot commit. PDF-only bot commits do not retrigger the build. A newer branch head prevents an older run from publishing stale PDFs. Both PDFs are also retained as workflow artifacts.

The build fails if the Springer PDF exceeds 10 pages or 10 MB, contains known author identifiers, has nonempty author metadata, omits a main section, has unresolved references/citations, or has overflowing boxes. A build failure leaves the last successful committed PDF in place; check Actions before submission.

Edit this folder's source and bibliography for Springer revisions. Root `sections/` and `main.tex` remain the separate IEEE version and are not automatically copied over.

Conference instructions: https://ichcsc.uem.edu.in/submissions/
