"""Simple linear fit helper.

Meant for use with :func:`scipy.optimize.curve_fit`:

    from scipy.optimize import curve_fit
    from src.fit_linear import fit_linear

    popt, _ = curve_fit(fit_linear, x, y, sigma=sig)
"""


def fit_linear(x, c0, c1):
    """Linear model ``y = c0 + c1 * x``."""
    return c0 + c1 * x
