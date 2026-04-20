"""Image-to-feature helper.

Loads an RGB image, takes the red channel, resamples it onto the 3086 x
1944 Mercator grid used for the seafloor-roughness features, and returns
a flat feature vector. Used for reading ``.png`` rasterizations of
unpublished bathymetric fields into the ML pipeline.
"""

import numpy as np
import skimage.io as skio
from scipy.interpolate import interp2d


def img_to_feature(file):
    """Read an image file and return a flattened red-channel feature."""
    img = skio.imread(file)
    red = img[:, :, 0]  # red channel only

    x2 = np.linspace(0, 1, 3086)
    y2 = np.linspace(0, 1, 1944)

    n1, n2 = red.shape
    if n1 > n2:
        x = np.linspace(0, 1, n1)
        y = np.linspace(0, 1, n2)
        interp = interp2d(x, y, red.T, kind="linear")
    else:
        x = np.linspace(0, 1, n2)
        y = np.linspace(0, 1, n1)
        interp = interp2d(x, y, red, kind="linear")

    return interp(x2, y2).flatten()
