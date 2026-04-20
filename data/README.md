# Data

This directory is intentionally (almost) empty. The raw datasets used by the
paper are all publicly available from their original providers; we don't
redistribute them. Pipeline-ready `.xyz` / `.nc` files expected by the
notebooks can be regenerated from the raw downloads, or fetched from a
preprocessed bundle if you want to reproduce the numbers exactly.

## Quick start

```bash
# from the repo root
export MESOSCALE_DATA_ROOT=$(pwd)/data
bash scripts/download_data.sh
```

If `MESOSCALE_DATA_ROOT` is not set, `src/paths.py` falls back to `./data`
relative to the current working directory, so running notebooks from the
repo root will work out-of-the-box after the bundle is in place.

## Expected layout after download

```
data/
├── sss/                                    # target: sea-surface-slope variability
│   ├── vari.xyz
│   ├── vari.30.100.xyz                     # mesoscale band (30–100 km)
│   └── vari.100.xyz                        # large-scale band (>100 km)
│
├── swh/                                    # significant wave height (multi-mission)
│
└── ML_features/
    ├── roughness/                          # Goff 2020 abyssal-hill roughness
    ├── topo/                               # SRTM15+ V2.3 bathymetry + gradient
    ├── VGG/                                # vertical gravity gradient + FAG
    ├── MDT/                                # DTU10 mean dynamic topography + gradient
    ├── N2/                                 # buoyancy frequency at three depths (WOA18)
    ├── mixed_layer/                        # Argo MLD + distance to thermocline
    ├── tides/                              # K1, M2 amplitude/speed (FES2014)
    ├── tides/currents/                     # FES2014 tidal currents
    ├── sediment/                           # GlobSed sediment thickness
    ├── spreading/                          # seafloor spreading rate + crustal age
    ├── critical_slope/jjbecker/            # SYNBATH critical-slope fractions
    ├── frct_crit/                          # M2-tide critical-slope fractions
    ├── distance/                           # distance to nearest thermocline boundary
    └── mask/                               # ocean / land / shallow-water flags
```

## Sources

| Variable group | Source | Reference |
|---|---|---|
| Along-track altimetry | Retracked 20-Hz waveforms (Sandwell group, 5 Hz after filtering) | Sandwell et al. 2019 |
| Bathymetry, roughness, gravity, VGG | SRTM15+ V2.3 | Tozer et al. 2019 |
| Abyssal-hill roughness | Goff statistical model | Goff 2020 |
| Synthetic bathymetry (critical slopes) | SYNBATH | Sandwell et al. 2022 |
| Mean dynamic topography | DTU10 + EGM2008 | Andersen & Knudsen 2009 |
| K₁, M₂ tides | FES2014 | Carrère et al. 2016 |
| Stratification (T, S → N²) | World Ocean Atlas 2018 | Locarnini et al. 2018 |
| Mixed layer depth | Argo MLD climatology | Holte et al. 2017 |
| Spreading rate, crustal age | Plate reconstruction | Seton et al. 2020 |
| Sediment thickness | GlobSed | Straume et al. 2019 |

All features are mapped to the paper's 7 arc-min × 5 arc-min Mercator grid
between 60°S and 60°N (2,677,475 ocean cells after masking).
