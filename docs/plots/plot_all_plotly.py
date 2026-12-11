from pathlib import Path
import sys
sys.path.insert(1, '../../')
import corecon as crc
import numpy as np
import plotly.graph_objs as go
from plotly.offline import get_plotlyjs

PLOTLY_BUNDLE = Path("plots/plotly.min.js")
# The standalone plots and their Sphinx pages sit in sibling directories.
PLOTLY_SCRIPT = "../" + PLOTLY_BUNDLE.as_posix()
LOWER_LIMIT_SYMBOL = "19"  # Plotly star-triangle-up
UPPER_LIMIT_SYMBOL = "20"  # Plotly star-triangle-down

def get_error(entry, err_label, dimension=None):
    error = getattr(entry, err_label, None)
    if error is None:
        return np.zeros(len(entry.values))
    error = np.asarray(error, dtype=float)
    if dimension is not None and error.ndim > 1:
        error = error[:, dimension]
    return np.where(np.isnan(error), 0.0, error)


def get_marker_symbols(entry):
    symbols = np.full(len(entry.values), "circle")
    symbols[entry.upper_lim] = UPPER_LIMIT_SYMBOL
    symbols[entry.lower_lim] = LOWER_LIMIT_SYMBOL
    return symbols


def legend_marker_order(symbols):
    # Plotly uses the first marker symbol in the trace for the legend.
    detections = np.flatnonzero(symbols == "circle")
    if detections.size and detections[0] != 0:
        first = detections[0]
        return np.concatenate(([first], np.arange(first), np.arange(first + 1, len(symbols))))
    return slice(None)


def add_range(figure, entry, name, x, error_x=None):
    def separate_points(values):
        # Plotly draws a legend line in lines mode, with gaps between the plotted bars.
        return np.column_stack((values, np.full(len(values), np.nan))).ravel()

    lower, upper = entry.values.T
    midpoint = lower / 2 + upper / 2
    lower_limits, upper_limits = entry.lower_lim, entry.upper_lim
    marker_counts = 2 * np.array([len(x), np.count_nonzero(lower_limits), np.count_nonzero(upper_limits)])
    if error_x is not None:
        error_x = {key: separate_points(values) for key, values in error_x.items()}
    figure.add_scatter(
        x=separate_points(np.concatenate((x, x[lower_limits], x[upper_limits]))),
        y=separate_points(np.concatenate((midpoint, lower[lower_limits], upper[upper_limits]))),
        error_x=error_x,
        error_y=dict(array=separate_points(upper - midpoint),
                     arrayminus=separate_points(midpoint - lower), symmetric=False),
        mode="lines+markers" if marker_counts[1:].any() else "lines",
        connectgaps=False,
        name=name,
        marker=dict(
            symbol=np.repeat(["circle", LOWER_LIMIT_SYMBOL, UPPER_LIMIT_SYMBOL], marker_counts),
            size=np.repeat([0, 8, 8], marker_counts),
        ),
        customdata=np.repeat(np.concatenate((entry.values, entry.values[lower_limits], entry.values[upper_limits])),
                             2, axis=0),
        hovertemplate="x = %{x}<br>Lower = %{customdata[0]}<br>Upper = %{customdata[1]}",
    )


def set_axis_range(axis, lower, upper, log):
    if log:
        axis.type = "log"
    elif lower < upper:
        padding = 0.05 * (upper - lower)
        axis.range = [lower - padding, upper + padding]


def plot_0d(param, xlab=None, ylab=None, xlog=False, ylog=False):

    print("plotting ", param)
    
    f = go.Figure()
    markersize = 8

    entries = crc.get(param)

    xmin, xmax = np.inf, -np.inf
    ymin, ymax = np.inf, -np.inf

    lcounter = 0
    for ik,k in enumerate(sorted(entries.keys())):

        print("  ", k)
        entry = entries[k]
        if not len(entry.values):
            continue

        x = ik + 0.1 * np.arange(len(entry.values))
        xmin = min(xmin, x.min())
        xmax = max(xmax, x.max())
        if getattr(entry, "data_structure", None) == "range":
            add_range(f, entry, k, x)
            ymin = min(ymin, entry.values.min())
            ymax = max(ymax, entry.values.max())
            continue

        err_up = get_error(entry, 'err_up')
        err_down = get_error(entry, 'err_down')
        ymin = min(ymin, (entry.values - err_down).min())
        ymax = max(ymax, (entry.values + err_up).max())

        symbols = get_marker_symbols(entry)
        order = legend_marker_order(symbols)

        trace =go.Scatter(x = x[order],
                          y = entry.values[order],
                          error_y = dict(array=err_up[order], arrayminus=err_down[order]),
                          mode = "markers",
                          name = k, # <a href='https://wwwmpa.mpa-garching.mpg.de/~egaraldi/thesan/data.html'>[source]</a>",
                          marker = dict(symbol=symbols[order], size=markersize, line=dict(width=2, color='DarkSlateGrey')),
                          text= "",
                          # customdata=np.array([entry.redshift, entry.err_down, entry.err_up]).T,       
                          # hovertemplate='<br>'.join([
                          #     '(%{x:.2f}, %{y:.2f}',
                          #     'z = %{customdata[0]:.2f}',
                          #     'err_up = %{customdata[1]:.2f}',
                          #     'err_down = %{customdata[2]:.2f}',
                          # ])
                          #hoverinfo='none'
                         )
        f.add_trace(trace)
        lcounter += 1

    set_axis_range(f.layout.xaxis, xmin, xmax, xlog)
    set_axis_range(f.layout.yaxis, ymin, ymax, ylog)

    if xlab is not None:
        f.update_xaxes(title=xlab.replace("$",""))

    if ylab is not None:
        f.update_yaxes(title=ylab.replace("$",""))
    else:
        f.update_yaxes(title=entries.field_symbol)

    f.write_html(f"plots/{param}.html", include_plotlyjs=PLOTLY_SCRIPT)



def plot_1d(param, xlab=None, ylab=None, xlog=False, ylog=False, x_descriptor="redshift"):

    print("plotting ", param)
    
    f = go.Figure()
    markersize = 8

    entries = crc.get(param)

    xmin, xmax = np.inf, -np.inf
    ymin, ymax = np.inf, -np.inf

    lcounter = 0
    for ik,k in enumerate(sorted(entries.keys())):

        print("  ", k)
        entry = entries[k]
        if not len(entry.values):
            continue

        if entry.ndim==1:
            entry.axes = np.expand_dims(entry.axes, axis=entry.ndim)
        
        w = entry.dimensions_descriptors == x_descriptor
        if not any(w):
            print("ERROR: missing %s dimension for entry %s in %s. I won't plot this."%(x_descriptor, k, param))
            return
        zdim = np.where(w)[0][0]

        x = entry.axes[:, zdim].astype(float)
        err_left = get_error(entry, 'err_left', zdim)
        err_right = get_error(entry, 'err_right', zdim)

        xmin = min(xmin, (x - err_left).min())
        xmax = max(xmax, (x + err_right).max())
        if getattr(entry, "data_structure", None) == "range":
            add_range(f, entry, k, x, dict(array=err_right, arrayminus=err_left))
            ymin = min(ymin, entry.values.min())
            ymax = max(ymax, entry.values.max())
            continue

        err_up = get_error(entry, 'err_up')
        err_down = get_error(entry, 'err_down')
        ymin = min(ymin, (entry.values - err_down).min())
        ymax = max(ymax, (entry.values + err_up).max())

        symbols = get_marker_symbols(entry)
        order = legend_marker_order(symbols)

        trace =go.Scatter(x = x[order],
                          y = entry.values[order],
                          error_x = dict(array=err_right[order], arrayminus=err_left[order]),
                          error_y = dict(array=err_up[order], arrayminus=err_down[order]),
                          mode = "markers",
                          name = k, # <a href='https://wwwmpa.mpa-garching.mpg.de/~egaraldi/thesan/data.html'>[source]</a>",
                          marker = dict(symbol=symbols[order], size=markersize, line=dict(width=2, color='DarkSlateGrey')),
                          text= "",
                          # customdata=np.array([entry.redshift, entry.err_down, entry.err_up]).T,       
                          # hovertemplate='<br>'.join([
                          #     '(%{x:.2f}, %{y:.2f}',
                          #     'z = %{customdata[0]:.2f}',
                          #     'err_up = %{customdata[1]:.2f}',
                          #     'err_down = %{customdata[2]:.2f}',
                          # ])
                          #hoverinfo='none'
                         )
        f.add_trace(trace)

        lcounter += 1

    set_axis_range(f.layout.xaxis, xmin, xmax, xlog)
    set_axis_range(f.layout.yaxis, ymin, ymax, ylog)

    if xlab is not None:
        f.update_xaxes(title=xlab.replace("$",""))
    else:
        f.update_xaxes(title='redshift')
        

    if ylab is not None:
        f.update_yaxes(title=ylab.replace("$",""))
    else:
        f.update_yaxes(title=entries.field_symbol)

    if len(f.data) == 1:
        f.update_layout(showlegend=True)
    f.write_html(f"plots/{param}.html", include_plotlyjs=PLOTLY_SCRIPT)


def plot_2d(param, xlab=None, ylab=None, xlog=False, ylog=False, x_descriptor="redshift"):

    print("plotting ", param)
    
    f = go.Figure()
    markersize = 8

    entries = crc.get(param)

    xmin, xmax = np.inf, -np.inf
    ymin, ymax = np.inf, -np.inf

    lcounter = 0
    for ik,k in enumerate(sorted(entries.keys())):

        print("  ", k)
        entry = entries[k]
        if not len(entry.values):
            continue

        if entry.ndim==1:
            entry.axes = np.expand_dims(entry.axes, axis=entry.ndim)
        
        w = entry.dimensions_descriptors == x_descriptor
        if not any(w):
            print("ERROR: missing %s dimension for entry %s in %s. I won't plot this."%(x_descriptor, k, param))
            return
        zdim = np.where(w)[0][0]

        #dimension to plot on x axis
        pdim = 0 if zdim > 0 else 1

        x = entry.axes[:, pdim].astype(float)
        err_left = get_error(entry, 'err_left', pdim)
        err_right = get_error(entry, 'err_right', pdim)

        xmin = min(xmin, (x - err_left).min())
        xmax = max(xmax, (x + err_right).max())
        if getattr(entry, "data_structure", None) == "range":
            add_range(f, entry, k, x, dict(array=err_right, arrayminus=err_left))
            ymin = min(ymin, entry.values.min())
            ymax = max(ymax, entry.values.max())
            continue

        err_up = get_error(entry, 'err_up')
        err_down = get_error(entry, 'err_down')
        ymin = min(ymin, (entry.values - err_down).min())
        ymax = max(ymax, (entry.values + err_up).max())

        symbols = get_marker_symbols(entry)
        order = legend_marker_order(symbols)

        trace =go.Scatter(x = x[order],
                          y = entry.values[order],
                          error_x = dict(array=err_right[order], arrayminus=err_left[order]),
                          error_y = dict(array=err_up[order], arrayminus=err_down[order]),
                          mode = "markers",
                          name = k, # <a href='https://wwwmpa.mpa-garching.mpg.de/~egaraldi/thesan/data.html'>[source]</a>",
                          marker = dict(symbol=symbols[order], size=markersize, line=dict(width=2, color='DarkSlateGrey')),
                          text= "",
                          customdata=entry.redshift[order],
                          # hovertemplate='<br>'.join([
                          #     '(%{x:.2f} + %{error_x['array'], %{y:.2f}',
                          #     'z = %{customdata[0]:.2f}',
                          #     'err_up = %{customdata[1]:.2f}',
                          #     'err_down = %{customdata[2]:.2f}',
                          # ])
                          #hoverinfo='none'
                         )
        f.add_trace(trace)

        lcounter += 1

    set_axis_range(f.layout.xaxis, xmin, xmax, xlog)
    set_axis_range(f.layout.yaxis, ymin, ymax, ylog)

    if xlab is not None:
        f.update_xaxes(title=xlab.replace("$",""))
    else:
        f.update_xaxes(title='redshift')
        

    if ylab is not None:
        f.update_yaxes(title=ylab.replace("$",""))
    else:
        f.update_yaxes(title=entries.field_symbol)

    f.write_html(f"plots/{param}.html", include_plotlyjs=PLOTLY_SCRIPT)


PLOTLY_BUNDLE.write_text(get_plotlyjs(), encoding="utf-8")

plot_1d("HII_fraction", ylab='x_HII')
plot_1d("HeIII_fraction", ylab='x_HeIII')
plot_2d("Lya_flux_power_spectrum", xlog=True, ylog=True, xlab="k [s/km]", ylab='P [km/s]')
plot_1d("mean_free_path", ylab='mfp [Mpc/h]')
plot_1d("IGM_temperature_mean_density", ylab='T_0 [K]')
plot_1d("effective_optical_depth_HI_Lya", ylab='tau_eff,HI')
plot_1d("effective_optical_depth_HeII_Lya", ylab='tau_eff,HeII')
plot_1d("HeII_to_HI_column_density_ratio", ylab='eta')
plot_2d("quasar_luminosity_function", xlab="M_1450", ylab='log(phi [Mpc^-3 mag^-1])')
plot_2d("UV_luminosity_function", xlab="M_UV", ylab='log(phi [Mpc^-3 mag^-1])')
plot_0d("optical_depth_CMB", ylab='tau_CMB')
plot_1d("sfrd", ylab='log(Psi [Msun yr^-1 Mpc^-3])')
plot_2d("Lya_spike_galaxy_correlation", xlab="proper distance [pMpc]", ylab='T(r)/<T>-1')#, x_descriptor="proper distance [pMpc]")
plot_2d("mass_gas_metallicity_relation", xlab="log(M_*/M_sun)", ylab='log(O/H)+12')
plot_2d("mass_stellar_metallicity_relation", xlab="log(M_*/M_sun)", ylab='log(Z/Z_sun)')
plot_2d("galaxy_main_sequence", ylog=True, xlab="log(M_*/M_sun)", ylab='SFR [Msun/yr]')
plot_1d("UV_slope", ylab='beta')
plot_1d("ionizing_photons_production_efficiency", ylab='log(csi_ion [Hz erg^-1])')
plot_1d("HI_photoionization_rate", ylab='Gamma_HI [s^-1]')
plot_1d("ionizing_photons_emission_rate", ylab='Ndot_ion [s^-1 Mpc^-3]')
plot_0d("reionization_midpoint", ylab='z_mid')
plot_1d("UV_luminosity_density", ylab='log(rho_UV [erg s^-1 Hz^-1 Mpc^-3])')
