"""Fraction of variance explained.

See https://en.wikipedia.org/wiki/Fraction_of_variance_unexplained
"""

import numpy as np


def FVE(data, fit_data, sig):
    """Fraction of variance explained by a fit, weighted by per-sample ``sig``.

    Parameters
    ----------
    data : array-like, shape (n,)
        Original observations.
    fit_data : array-like, shape (n,)
        Predictions from the fit.
    sig : array-like, shape (n,)
        Per-sample uncertainty, used to weight the residual and total
        sums of squares.

    Returns
    -------
    float
        ``1 - sum(((data - fit_data) / sig) ** 2) / sum(((data - mean(data)) / sig) ** 2)``.
    """
    data = np.asarray(data, dtype=float)
    fit_data = np.asarray(fit_data, dtype=float)
    sig = np.asarray(sig, dtype=float)

    m_data = np.mean(data)
    ss_err = np.sum(((data - fit_data) / sig) ** 2)
    ss_tot = np.sum(((data - m_data) / sig) ** 2)
    return 1.0 - ss_err / ss_tot
