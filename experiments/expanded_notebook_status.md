# Expanded notebook status

## Evidence supplied

VERITAS_FFPP_Resume_Fixed(2).ipynb reports 5,000 expected nonempty official c23 files and 4,999 usable category-specific videos with 49,990 frames. The saved split counts are train 3,600, validation 700 and test 699. Test Deepfakes has 139 usable videos, all other split/category cells have 140 or 720 as appropriate. All 5,000 preprocessing ZIPs were reused. The saved training cell stopped at its GPU assertion on a CPU runtime.

VERITAS_Full_11529_Video_Research_Colab_(1)(1).ipynb reports the dataset inventory and split loading, with earlier setup errors and later NameError outputs. Its training and evaluation cells have no saved outputs. The filename does not establish an 11,529-video experiment.

These notebooks contain code for expanded training, per-method reporting, paired source-group bootstrap intervals, optional external testing and repeat-seed aggregation. No completed expanded model metrics, confidence intervals or Celeb-DF results were supplied. Keep existing pilot results separate.

## Needed after GPU training

Export comparison.csv, config.json, manifest.csv, ffpp_preprocessing_coverage.csv, both model histories and frame/video predictions, paper_per_manipulation.csv and paper_bootstrap_ci.csv. Retain checkpoints privately. Verify source-pair grouping and recompute metrics from predictions.

For external evaluation, enable RUN_CELEB_DF only with authorized Celeb-DF-v2 data and report the official test-list coverage, failures and metrics. For repeated seeds, retain matched runs with the same data seed and manifest and at least three distinct training seeds. Report means and standard deviations across runs. A full-inventory Celeb-DF evaluation overlaps the official test list.

## Implementation cautions

The expanded loss is inverse-frequency class-weighted cross-entropy. The pilot used unweighted loss. Compare both models under matched settings. Verify cache provenance and actual manifest contents before publication. The expanded preparation output alone cannot verify model quality.
