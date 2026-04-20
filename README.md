# Global Mesoscale Ocean Variability from Multiyear Altimetry

[![DOI](https://img.shields.io/badge/DOI-10.1175%2FAIES--D--21--0008.1-blue)](https://doi.org/10.1175/AIES-D-21-0008.1)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Machine-learning analysis of the physical drivers of global sea-surface-slope (SSS) variability in the mesoscale (30–100 km) and large-scale (>100 km) wavelength bands, using ~30 years of multi-mission satellite altimetry. Companion code for:

> **Yu, Y., Gille, S. T., Sandwell, D. T., & McAuley, J. (2022).** Global Mesoscale Ocean Variability from Multiyear Altimetry: An Analysis of the Influencing Factors. *Artificial Intelligence for the Earth Systems*, 1(3). [doi:10.1175/AIES-D-21-0008.1](https://doi.org/10.1175/AIES-D-21-0008.1)

---

## Highlights

- Predicts global SSS variability in two wavelength bands — **mesoscale (30–100 km)** and **large-scale (>100 km)** — across **2.68 million** 7 arc-min × 5 arc-min grid cells between 60°S and 60°N.
- Uses along-track altimetry from **eight missions** (Geosat, Envisat, CryoSat-2, Jason-1/2, SARAL/AltiKa, Sentinel-3A/3B) spanning **1992–2021**.
- Models the variability as a function of a **27-dimensional feature space** covering seafloor tectonics (roughness, bathymetry, gravity, spreading rate, age), general circulation (MDT and its gradient), tides (K₁/M₂ amplitude and speed), stratification (N² at three depths, MLD, sediment thickness, M₂-tide critical slope), geography (latitude, ocean basin, distance to nearest thermocline boundary), and observations (significant wave height).
- Compares three approaches: **correlation baseline** (following Gille et al. 2000), **linear regression**, and **gradient-boosted trees (LightGBM)**.
- **Boosted trees achieve R² = 0.563 at mesoscale and R² = 0.776 at large scale** — a 9× and 78× improvement over the correlation baseline respectively.
- Identifies **distance to nearest thermocline boundary**, **significant wave height**, **MDT gradient**, **absolute latitude**, **seafloor roughness**, **ocean basins**, **M₂ tidal speed**, **K₁ tidal amplitude**, and **upper-ocean N²** as the dominant drivers of mesoscale variability.
- Diagnoses where ML falls short: regions like the **Amazon outflow** cannot be predicted from these features, pointing to physical processes (e.g., internal tides from local mouth dynamics) that are not captured by the input set.

---

## Results at a glance

**Prediction performance** (held-out blocks, averaged over 30 randomized train/test splits):

| Band | Method | R² | MSE (μrad²) |
|------|--------|-----:|------------:|
| Mesoscale (30–100 km) | Correlation-only (Gille 2000) | 0.064 | 0.015 |
| Mesoscale (30–100 km) | Linear regression (27 features) | 0.381 | 0.010 |
| **Mesoscale (30–100 km)** | **LightGBM (27 features)** | **0.563** | **0.007** |
| Large-scale (>100 km) | Correlation-only | 0.010 | 0.208 |
| Large-scale (>100 km) | Linear regression | 0.667 | 0.070 |
| **Large-scale (>100 km)** | **LightGBM** | **0.776** | **0.047** |

Predicted global maps and error fields are shown in Figs. 4 and 5 of the paper.

---

## Repository structure

```
.
├── README.md
├── LICENSE                       # MIT
├── CITATION.cff
├── requirements.txt
├── environment.yml
│
├── data/
│   ├── README.md                 # download instructions and dataset versions
│   └── .gitkeep
│
├── src/
│   ├── __init__.py
│   ├── paths.py                  # single DATA_ROOT config
│   ├── fve.py                    # fraction of variance explained
│   ├── fit_linear.py             # simple linear fit helper
│   ├── reshape_matrix.py         # grid→matrix reshaping by ocean mask
│   ├── significance.py           # correlation-significance threshold
│   ├── gmt_plot.py               # PyGMT global-map helper
│   └── img_to_feature.py         # image-to-feature helper
│
├── notebooks/
│   ├── 00_figure1_observed_variability.ipynb
│   ├── 01_land_mask_flag.ipynb
│   ├── 02_build_27_features.ipynb
│   ├── 03_correlation_baseline.ipynb
│   ├── 04_linear_regression.ipynb
│   ├── 05_boosted_trees.ipynb              ★ main showcase
│   ├── 06_boosted_trees_global_maps.ipynb
│   └── ablations/                          # per-basin, feature ablation, sensitivity
│
├── scripts/
│   └── download_data.sh
│
├── configs/
│   └── lightgbm_default.yaml
│
└── docs/
    └── figures/
```

---

## Installation

```bash
git clone https://github.com/yaoyu9404/mesoscale-ocean-variability.git
cd mesoscale-ocean-variability

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

export MESOSCALE_DATA_ROOT=/path/to/your/data
```

Core dependencies: `lightgbm`, `scikit-learn`, `xarray`, `netCDF4`, `dask`, `pygmt`, `matplotlib`, `numpy`, `scipy`, `pandas`, `gsw`.

---

## Data

All inputs are publicly available. None are redistributed in this repo — `scripts/download_data.sh` fetches them.

| Variable group | Source | Resolution | Reference |
|---|---|---|---|
| Along-track altimetry (Geosat, Envisat, CryoSat-2, Jason-1/2, SARAL/AltiKa, Sentinel-3A/3B) | Retracked 20-Hz waveforms (Sandwell group) | 5 Hz after filtering | Sandwell et al. 2019 |
| Bathymetry, roughness, free-air gravity, VGG | SRTM15+ V2.3 | 15 arc-s | Tozer et al. 2019 |
| Abyssal-hill roughness | Goff (2020) statistical model | — | Goff 2020 |
| Synthetic bathymetry (critical-slope fractions) | SYNBATH | 15 arc-s | Sandwell et al. 2022 |
| Mean dynamic topography | DTU10 + EGM2008 geoid | 1 arc-min | Andersen & Knudsen 2009 |
| K₁, M₂ tidal amplitude & speed | FES2014 | 1/16° | Carrère et al. 2016 |
| Stratification (T, S → N²) | World Ocean Atlas 2018 | 0.25° | Locarnini et al. 2018 |
| Mixed layer depth | Argo MLD climatology | 1° | Holte et al. 2017 |
| Seafloor spreading rate, crustal age | Plate reconstruction | 0.1° | Seton et al. 2020 |
| Sediment thickness | GlobSed | 5 arc-min | Straume et al. 2019 |
| Significant wave height | Multi-mission altimeter waveform | Along-track | This study |

All features are processed to a common 7 arc-min × 5 arc-min Mercator grid between 60°S and 60°N (2,677,475 grid cells after land, lake, and shallow-water masking).

---

## Citation

```bibtex
@article{Yu2022MesoscaleVariability,
  author  = {Yu, Yao and Gille, Sarah T. and Sandwell, David T. and McAuley, Julian},
  title   = {Global Mesoscale Ocean Variability from Multiyear Altimetry:
             An Analysis of the Influencing Factors},
  journal = {Artificial Intelligence for the Earth Systems},
  volume  = {1},
  number  = {3},
  year    = {2022},
  doi     = {10.1175/AIES-D-21-0008.1}
}
```

---

## License

Code is released under the **MIT License**. Third-party datasets retain their original licenses. The paper itself is © 2022 American Meteorological Society.

---

## Contact

**Yao Yu** — [yaoyu.9404@gmail.com](mailto:yaoyu.9404@gmail.com) · [yaoyu9404.github.io](https://yaoyu9404.github.io) · [@yaoyu9404](https://github.com/yaoyu9404)
