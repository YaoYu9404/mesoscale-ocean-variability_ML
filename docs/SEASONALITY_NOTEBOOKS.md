# Seasonality-dependent cells

A handful of cells in this repo read from `DATA_ROOT / seasonality/`. That
directory is an input bundle from a separate, later paper (Yu et al. 2023,
seasonal decomposition of the mesoscale) and is **not required** to
reproduce the AIES 2022 paper. Every core result in AIES 2022 comes from
cells that read `DATA_ROOT / sss/vari.*.xyz`, not from the seasonality
subtree.

Affected cells are marked below. If the seasonality bundle is unavailable
on your machine, simply skip those cells; the notebook will otherwise run
end-to-end.

## Files and cells that read from `seasonality/`

### Core pipeline

| Notebook | Cell | Uses |
|---|---|---|
| `01_land_mask_flag.ipynb` | reads `seasonality/sss_30_100/`, `seasonality/sss_100/` | Creates an auxiliary mask for the 2023 seasonality paper. Not required for AIES 2022 results. |
| `01b_land_mask_flag_smooth.ipynb` | reads `seasonality/sss_30_100_smooth/`, `seasonality/sss_100_smooth/`, `seasonality/mask/` | Same as above, smoothed version. Entirely for the 2023 paper. |
| `02_build_27_features.ipynb` | reads `seasonality/sss_30_100/` | Secondary check against a seasonally-averaged target. Not used in the reported R² numbers. |
| `03_correlation_baseline.ipynb` | reads `seasonality/sss_30_100/` | Sanity check: compares correlation-baseline R² to seasonal version. Not required. |
| `04b_linear_regression_prediction.ipynb` | reads `seasonality/sss_30_100/` | Same as above, linear-regression version. |
| `04c_linear_regression_prediction_v2.ipynb` | reads `seasonality/sss_30_100/` | Same. |
| `06_boosted_trees_global_maps.ipynb` | reads `seasonality/sss_30_100/` | Secondary figure; skip if data is unavailable. |

### Ablations

| Notebook | Uses |
|---|---|
| `ablations/linearreg_fakefeatures.ipynb` | reads `seasonality/sss_30_100/` |

## Reproducing AIES 2022 without the seasonality bundle

All headline numbers (`R² = 0.563` mesoscale, `R² = 0.776` large-scale)
come from:

- `02_build_27_features.ipynb` (feature construction, non-seasonality cells only)
- `03_correlation_baseline.ipynb` (first half of the notebook)
- `04_linear_regression.ipynb` (all cells)
- `05_boosted_trees.ipynb` (**all cells; no seasonality usage**)
- `06_boosted_trees_global_maps.ipynb` (up through the seasonality cell)

If the seasonality path is missing you'll see a `FileNotFoundError` from
the relevant cell; skip it and continue.

## Why is this here at all?

The 2022 AIES paper and the 2023 seasonality paper share a large fraction
of feature-engineering code. During active research we kept them in a
single notebook tree. The public release cleanly separates the two — only
this small set of cells still references the companion bundle.
