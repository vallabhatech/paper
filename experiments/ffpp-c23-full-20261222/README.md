# FF++ c23 full run — 22 December 2026

All 26 files extracted byte-for-byte from `VERITAS_Paper_Outputs_20261222_144959.zip`. `SHA256SUMS` records their hashes. Dataset images and model checkpoints are not included.

## Verified evidence

- 4,999 videos / 49,990 frames, with ten frames per video.
- Train: 3,600 videos; validation: 700; test: 699 (140 originals, 559 manipulated).
- Source-pair IDs do not cross splits: 360 training, 70 validation, 70 test pairs. This does not independently establish identity separation.
- Deepfakes/842_714 is marked unusable with two face frames and is excluded.
- Frame predictions match the test manifest. Their means match the exported video probabilities.
- Confusion counts, overall metrics and per-manipulation metrics recompute from predictions.
- Both models: 86.55% accuracy. Xception AUC 0.922949 / F1 0.916961; CBAM AUC 0.920394 / F1 0.917254.
- Reported paired bootstrap intervals include zero; bootstrap draws are not exported and have not been reconstructed.
- `paper_repeated_seeds.csv` has count=1 per model, not multi-seed evidence.

Run `python3 scripts/validate_full_results.py` from the repository root (requires pandas, numpy, scikit-learn).

## File map

- `paper_*.csv`: all nine exported paper tables (dataset distribution, performance, ablation, confusion, bootstrap, frame/video, family, size, seed summary).
- `comparison.csv`: unrounded overall metrics and training times.
- `*_predictions.csv`: two frame and two video prediction files.
- `*_history.csv`: five epochs per model, split into head training and fine-tuning.
- Six PNG files: ROC, family AUC, two confusion matrices, two loss curves.
- `config.json`, `manifest.csv`, `ffpp_preprocessing_coverage.csv`, `README_EXPORT.txt`: configuration, sample provenance, exclusions and original export notes.

## Scope

This run supersedes the 440-video pilot in both manuscripts. The old experiment remains in `../ffpp-c23-pilot/`; its three-seed, JPEG and Grad-CAM outputs must not be attributed to this run. No Celeb-DF, c40, new Grad-CAM or robustness results are included. The configuration does not record optimizer, learning rates, exact unfrozen layers, detector, normalization or checkpoint-selection code; recover these from the notebook before claiming full reproducibility. Model size units are retained as the export labels them (MB).
