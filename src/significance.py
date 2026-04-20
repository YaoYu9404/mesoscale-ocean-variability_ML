"""Correlation-coefficient significance threshold for Gaussian samples."""

import numpy as np
from scipy.special import erfinv


def significance(N, sig_level):
    """Return the correlation-coefficient magnitude that corresponds to
    ``sig_level`` probability for a Gaussian sample of size ``N``.

    Parameters
    ----------
    N : int
        Sample size.
    sig_level : float
        Significance level in (0, 1), e.g. ``0.95``.

    Returns
    -------
    float
        ``sqrt(2/N) * erfinv(sig_level)``.
    """
    return np.sqrt(2.0 / N) * erfinv(sig_level)
