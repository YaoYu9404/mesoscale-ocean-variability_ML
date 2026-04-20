"""PyGMT helper for global ocean-map rendering."""

import pygmt


def gmt_plot(
    data,
    cmap_name="rainbow",
    c_min=0.5,
    c_max=4.5,
    anot=1,
    region_size=(0, 360, -81, 81),
    plot_name="slope",
    unit="microradian",
    fname=None,
):
    """Render a global map of a 2-D field using PyGMT.

    Parameters
    ----------
    data : xarray.DataArray or path to NetCDF
        Gridded 2-D field to plot.
    cmap_name : str
        PyGMT colormap name.
    c_min, c_max : float
        Colormap limits.
    anot : float
        Colorbar annotation interval.
    region_size : tuple of 4 floats
        ``(lon_min, lon_max, lat_min, lat_max)`` in degrees.
    plot_name : str
        Title appearing at the top of the map.
    unit : str
        Label on the colorbar.
    fname : str or None
        If provided, save the figure at 300 dpi.

    Returns
    -------
    pygmt.Figure
        The rendered figure handle.
    """
    fig = pygmt.Figure()
    pygmt.makecpt(
        cmap=cmap_name,
        series=[c_min, c_max, (c_max - c_min) / 40.0],
        background="o",
    )
    fig.grdimage(
        grid=data,
        projection="M15c",
        region=list(region_size),
        cmap=True,
    )
    fig.coast(
        shorelines=True,
        land="gray",
        frame=["af", f'WSne+t"{plot_name}"'],
    )
    fig.colorbar(frame=[f"a{anot}", f"y+l{unit}"])

    if fname:
        print(f"saving figure to {fname}")
        fig.savefig(fname, dpi=300)
    fig.show()
    return fig
