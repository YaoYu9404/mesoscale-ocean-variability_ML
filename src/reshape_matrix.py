"""Reshape a list of 2-D feature grids into the flat ``(n_features, n_ocean)`` matrix expected by the ML models."""

import numpy as np


def reshape_matrix(grid, flag):
    """Stack 2-D feature grids into a matrix, keeping only ocean cells.

    Parameters
    ----------
    grid : list of numpy.ndarray, each shape (nlon, nlat)
        Feature fields on the 7 arc-min x 5 arc-min Mercator grid.
    flag : numpy.ndarray of bool, shape (nlon * nlat,)
        Ocean mask, flattened in the same order as ``grid[i].ravel()``.
        True = keep.

    Returns
    -------
    numpy.ndarray, shape (len(grid), flag.sum())
        Feature matrix over ocean cells only.
    """
    n_features = len(grid)
    nlon, nlat = grid[0].shape

    if len(flag) != nlon * nlat:
        raise ValueError(
            f"flag length {len(flag)} != nlon*nlat {nlon * nlat}. "
            "Check that the mask matches the feature grid shape."
        )

    flat = np.empty((n_features, nlon * nlat), dtype=float)
    for i in range(n_features):
        flat[i, :] = np.ravel(grid[i])

    return flat[:, flag.astype(bool)]
