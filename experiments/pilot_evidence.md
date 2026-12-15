# Pilot evidence and reproducibility

Source: supplied Colab config.json, manifest.csv, comparison.csv, paper_* summary tables, both model histories and both frame/video prediction exports. No raw face images, model weights, or source-video identifiers are redistributed in this commit.

- Config: mirror (terrich1/ff-images-dataset), unverified compression, original and Deepfakes, seed 42, 299x299, batch 8, head 3 epochs, fine-tune 2 epochs, T4, torch 2.14.1+cu130, timm 1.0.31.
- Manifest audit: 200 videos, 2,000 frames; 140/30/30 train/validation/test videos, balanced classes; 10 frames per video; 0 duplicate split/label/video/frame keys; 0 source-ID components crossing recorded splits. Identity-level separation and original benchmark provenance not independently verified.
- Predictions: both models' 30 video keys match manifest test keys; per-video means match exported scores within 1.2e-16. Recomputed confusion matrices, accuracy, precision, recall, F1 and ROC-AUC agree with supplied summaries. Fake=1; threshold=0.5.
- Figures are vector LaTeX reconstructions of supplied ROC, confusion matrices and loss graphs. ROC vertices use the exported video probabilities; loss values are from the histories. The underlying files should be retained privately subject to dataset terms.
- Parameter counts and elapsed times are from supplied exports; weights and raw run logs were not supplied for independent verification.
- Pending: Celeb-DF, robustness, Grad-CAM, multiple seeds, channel-only/spatial-only ablation, calibration, inference latency and verified compression provenance.

## Notebook output trace

The supplied `VERITAS_Xception_AutoResume_Colab (3).ipynb` includes saved outputs for both models, the frame/video comparison, model complexity and dataset distribution. The epoch metrics in `notebook_training_history.csv` were transcribed from the saved training-cell output. Epoch numbers are global (1–5) and scores are fractions. This is an output transcription, not a new training run.

The notebook reports 30 test videos and 300 test frames. At threshold 0.5, video FPR/FNR are 0.20/0.20 for Xception and 0.00/0.40 for Xception with CBAM. These rates use 15 real and 15 fake videos. CBAM's selected checkpoint is epoch 4 by validation video AUC; Xception's is epoch 5.

The notebook alone does not provide the underlying manifest or prediction CSVs as standalone files for independent reanalysis. The earlier audit above refers to the previously supplied exports. To reproduce that audit, retain the original run's manifest, per-frame and per-video predictions, histories and configuration privately under the dataset terms. Saved notebook outputs can be stale if cells were rerun out of order.
