"""
Single source of truth for data directories.

Set MESOSCALE_DATA_ROOT in the environment to point at the folder
where the data bundle is unpacked (see scripts/download_data.sh).
If unset, this defaults to ``./data`` relative to the repository root.

Feature directory names follow the layout of the data release bundle.
"""

import os
from pathlib import Path

# Allow users to override the root via environment variable.
# Fall back to repo-local ./data/ for a local, out-of-box workflow.
DATA_ROOT = Path(os.environ.get("MESOSCALE_DATA_ROOT", "data")).resolve()

# --- Target variable (sea-surface-slope variability, mesoscale + large-scale)
SSS = DATA_ROOT / "sss"

# --- Along-track altimeter observations
SWH = DATA_ROOT / "swh"

# --- 27-dimensional feature groups
_FEATURES = DATA_ROOT / "ML_features"

ROUGHNESS   = _FEATURES / "roughness"
MDT         = _FEATURES / "MDT"
SEDIMENT    = _FEATURES / "sediment"
N2          = _FEATURES / "N2"
CRIT_SLOPE  = _FEATURES / "critical_slope" / "jjbecker"
FRCT_CRIT   = _FEATURES / "frct_crit"
MIXED_LAYER = _FEATURES / "mixed_layer"
TOPO        = _FEATURES / "topo"
VGG         = _FEATURES / "VGG"
SPREADING   = _FEATURES / "spreading"
TIDES       = _FEATURES / "tides"
TIDE_CURRENTS = _FEATURES / "tides" / "currents"
DISTANCE    = _FEATURES / "distance"
MASK        = _FEATURES / "mask"

# --- Cross-paper (2023 seasonality study) — only a handful of AIES notebooks
# reference these files. See docs/SEASONALITY_NOTEBOOKS.md for which ones.
SEASONALITY = DATA_ROOT / "seasonality"


def as_dir(path: Path) -> str:
    """Return *path* as a string that always ends with ``/`` so it can be
    concatenated with a filename in legacy notebook-style code:

        add = as_dir(MDT)            # → '/.../MDT/'
        ds  = xr.open_dataset(add + 'MDT_DTU10.nc')
    """
    s = str(path)
    return s if s.endswith(os.sep) else s + os.sep
