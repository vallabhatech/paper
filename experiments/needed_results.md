# Remaining evidence for the paper

## Recover the current run
Export the original VERITAS_Paper_Results.zip, including config.json, manifest.csv, comparison.csv, both *_history.csv, both *_frame_predictions.csv and *_video_predictions.csv. Keep checkpoints privately for verification. Verify dataset provenance, access terms, compression and source-pair split mapping. Record software versions and GPU. Notebook outputs alone cannot establish the full manifest audit.

## Priority experiments
1. Repeat the matched baseline and CBAM experiment with at least three seeds. Report per-seed video metrics, mean and standard deviation, and source-group-aware confidence intervals where feasible. Keep splits and model selection fixed.
2. Evaluate frozen source-trained checkpoints on the official Celeb-DF-v2 test list. Report sample counts, video AUC, accuracy, precision, recall, F1, specificity and TP/TN/FP/FN. Document face detection failures and aggregation.
3. Evaluate more FF++ manipulation methods and verified compression levels. Record per-method and per-compression counts and metrics, with identical evaluation rules.
4. Train channel-only and spatial-only variants under matched settings if claiming separate attention contributions. Report the same metrics and parameter counts.

## Additional evidence for broader claims
- Robustness: specify codec, quality, resolution or blur settings, sample counts and clean versus degraded metrics.
- Explainability: provide representative Grad-CAM overlays for correct and incorrect predictions, the target layer and selection protocol.
- Calibration: report Brier score, ECE with binning, and reliability plots using held-out data.
- Deployment: measure end-to-end and model-only latency, hardware, batch size, warm-up and repeated timings. Report median and p95.
- Document limitations and privacy protections. Use validation data for threshold selection and keep test data untouched.

## Updated priority after expanded preparation

The expanded FF++ notebook reports 4,999 usable videos, but no completed GPU training. First finish both models on the prepared manifest and export their measured results. Then run external evaluation and matched repeat seeds. See expanded_notebook_status.md for the exact export list.
