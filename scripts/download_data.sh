#!/usr/bin/env bash
#
# download_data.sh
# ----------------
# Downloads the raw public datasets needed to reproduce
# Yu et al. (2022, AIES).
#
# This script assumes `curl` or `wget` and `unzip` are available.
# Target directory is either $MESOSCALE_DATA_ROOT or ./data.
#
# NOTE: a fully reproducible "one-click" bundle is not yet published.
# Please request the pre-gridded .xyz feature bundle directly from the
# authors (contact at the bottom of the README) until one is released.
set -euo pipefail

DATA_ROOT="${MESOSCALE_DATA_ROOT:-$(pwd)/data}"
echo "Target data directory: $DATA_ROOT"
mkdir -p "$DATA_ROOT"

fetch() {
    local url="$1"
    local out="$2"
    mkdir -p "$(dirname "$out")"
    if [ -f "$out" ]; then
        echo "  [skip] $out already exists"
        return
    fi
    echo "  → $url"
    if command -v curl >/dev/null 2>&1; then
        curl -fL "$url" -o "$out"
    else
        wget -q "$url" -O "$out"
    fi
}

echo
echo "[1/10] Bathymetry & free-air gravity (SRTM15+ V2.3)"
echo "       https://topex.ucsd.edu/pub/srtm15_plus/"
echo "       Manual: download SRTM15_V2.3.nc to $DATA_ROOT/ML_features/topo/"

echo
echo "[2/10] Abyssal-hill roughness (Goff 2020)"
echo "       https://www.ig.utexas.edu/marine-and-tectonics/goff/"
echo "       Manual: place Goff roughness grid in $DATA_ROOT/ML_features/roughness/"

echo
echo "[3/10] Mean dynamic topography (DTU10)"
echo "       https://ftp.space.dtu.dk/pub/DTU10/"
echo "       Manual: DTU10MDT.nc → $DATA_ROOT/ML_features/MDT/"

echo
echo "[4/10] K1, M2 tides (FES2014)"
echo "       https://www.aviso.altimetry.fr/en/data/products/auxiliary-products/global-tide-fes.html"
echo "       Requires free AVISO registration."

echo
echo "[5/10] Stratification — WOA 2018"
echo "       https://www.ncei.noaa.gov/products/world-ocean-atlas"
echo "       (1° temperature + salinity → compute N² with gsw)"

echo
echo "[6/10] Mixed layer depth (Argo MLD climatology, Holte et al. 2017)"
echo "       http://mixedlayer.ucsd.edu/"

echo
echo "[7/10] Seafloor spreading rate + age (Seton et al. 2020)"
echo "       https://www.earthbyte.org/gplates-and-earthbyte-data/"

echo
echo "[8/10] Sediment thickness (GlobSed, Straume et al. 2019)"
echo "       https://www.ngdc.noaa.gov/mgg/sedthick/"

echo
echo "[9/10] Significant wave height + along-track altimetry"
echo "       Multi-mission archive maintained by the Sandwell group."
echo "       Please contact the authors for the processed 5-Hz bundle."

echo
echo "[10/10] Target variable (sea-surface-slope variability)"
echo "        vari.xyz, vari.30.100.xyz, vari.100.xyz"
echo "        → $DATA_ROOT/sss/"
echo "        Please contact the authors; pre-gridded .xyz files."

echo
echo "Most public downloads require manual steps (AVISO registration, FTP,"
echo "etc.). When the reproduction bundle is released, this script will be"
echo "updated to fetch it automatically."
