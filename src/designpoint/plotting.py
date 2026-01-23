"""Main plotting functionality for design point search visualization."""

from typing import List, Callable, Tuple
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.axes import Axes

from .grid import create_grid, evaluate_function_on_grid
from .validators import validate_inputs


# Default plotting parameters
DEFAULT_KWARGS_PLOT = {
    # Grid parameters
    'n_range': (0, 100),
    'T_range': (0, 10),
    'n_points': 100,

    # Figure parameters
    'figsize': (10, 8),
    'dpi': 100,

    # Axes parameters
    'xlabel': r'Density $(10^{19}m^{-3})$',
    'ylabel': r'$T_e$ (eV)',
    'title': 'SLAM Design Point Search',
    'grid': True,
    'xscale': 'linear',  # 'linear' or 'log'
    'yscale': 'linear',  # 'linear' or 'log'

    # Per-function styling
    'colors': ['blue', 'red', 'green', 'orange', 'purple', 'brown', 'pink', 'gray'],
    'linestyles': ['solid', 'dashed', 'dashdot', 'dotted'],
    'linewidths': [1.5],
    'labels': None,  # List of labels for legend

    # Contour labeling
    'add_labels': False,
    'label_fontsize': 8,

    # Legend
    'show_legend': True,
    'legend_loc': 'best',

    # Output
    'show_plot': True,
    'save_path': None,
}


def design_plot(
    function_list: List[Callable],
    contours: List[List[float]],
    kwargs_parameters: dict,
    kwargs_plot: dict
) -> Tuple[Figure, Axes]:
    """
    Plot 2D contours of multiple functions with different constraint levels.

    This function creates a 2D contour plot overlaying multiple functions,
    each evaluated on a grid of (n, T) values where n represents density and
    T represents electron temperature. It's designed for visualizing design
    space constraints in SLAM and similar optimization problems.

    Parameters
    ----------
    function_list : List[Callable]
        List of functions, each with signature func(n, T, **kwargs) -> float
        where n is density and T is electron temperature.
        Functions can accept either scalar or numpy array inputs.
    contours : List[List[float]]
        List of contour levels for each function.
        len(contours) must equal len(function_list).
        Example: [[0], [10, 20], [0, 5, 10]] for 3 functions.
    kwargs_parameters : dict
        Parameters to pass to all functions in function_list.
        These are shared across all functions.
    kwargs_plot : dict
        Plotting configuration parameters. Merged with defaults.
        See DEFAULT_KWARGS_PLOT for available options.

    Returns
    -------
    fig : matplotlib.figure.Figure
        Figure object for further customization
    ax : matplotlib.axes.Axes
        Axes object for further customization

    Raises
    ------
    ValueError
        If function_list and contours have different lengths,
        or if ranges/parameters are invalid
    TypeError
        If functions are not callable or types are incorrect

    Examples
    --------
    Single constraint function:

    >>> def density_constraint(n, T, min_density=10):
    ...     return n / T - min_density
    >>>
    >>> fig, ax = design_plot(
    ...     function_list=[density_constraint],
    ...     contours=[[0]],  # Zero contour = constraint boundary
    ...     kwargs_parameters={'min_density': 10},
    ...     kwargs_plot={
    ...         'n_range': (0, 1000),
    ...         'T_range': (0, 100),
    ...         'title': 'SLAM Density Constraint'
    ...     }
    ... )

    Multiple constraint functions:

    >>> def constraint1(n, T, alpha=1.0):
    ...     return n * T - alpha
    >>> def constraint2(n, T, beta=2.0):
    ...     return n**2 + T**2 - beta
    >>>
    >>> fig, ax = design_plot(
    ...     function_list=[constraint1, constraint2],
    ...     contours=[[0, 10, 20], [0, 50, 100]],
    ...     kwargs_parameters={'alpha': 5.0, 'beta': 100.0},
    ...     kwargs_plot={
    ...         'n_range': (0, 20),
    ...         'T_range': (0, 10),
    ...         'labels': ['Constraint 1', 'Constraint 2'],
    ...         'colors': ['blue', 'red']
    ...     }
    ... )
    """
    # 1. Validate inputs
    validate_inputs(function_list, contours, kwargs_plot)

    # 2. Merge kwargs_plot with defaults
    plot_params = DEFAULT_KWARGS_PLOT.copy()
    plot_params.update(kwargs_plot)

    # 3. Create grid
    N, T = create_grid(
        n_range=plot_params['n_range'],
        T_range=plot_params['T_range'],
        n_points=plot_params['n_points'],
        xscale=plot_params['xscale'],
        yscale=plot_params['yscale']
    )

    # 4. Evaluate each function on grid
    Z_values = []
    for func in function_list:
        Z = evaluate_function_on_grid(func, N, T, kwargs_parameters)
        Z_values.append(Z)

    # 5. Create figure and axes
    fig, ax = plt.subplots(figsize=plot_params['figsize'], dpi=plot_params['dpi'])

    # 5.5. Transform coordinates for log scale to avoid clabel issues
    # When using log scale, plot in log-transformed coordinates to keep matplotlib
    # in linear space, then manually set ticks. This fixes clabel truncation issues.
    use_log_x = plot_params['xscale'] == 'log'
    use_log_y = plot_params['yscale'] == 'log'
    
    if use_log_x:
        N_plot = np.log10(N)
    else:
        N_plot = N
        
    if use_log_y:
        T_plot = np.log10(T)
    else:
        T_plot = T

    # 6. Plot contours with styling
    contour_sets = []
    num_functions = len(function_list)

    # Prepare style cycling
    colors = plot_params['colors']
    linestyles = plot_params['linestyles']
    linewidths = plot_params['linewidths']
    labels = plot_params['labels'] if plot_params['labels'] is not None else [None] * num_functions

    for i, (Z, levels) in enumerate(zip(Z_values, contours)):
        # Cycle through styles if not enough provided
        color = colors[i % len(colors)]
        linestyle = linestyles[i % len(linestyles)]
        linewidth = linewidths[i % len(linewidths)]
        label = labels[i] if i < len(labels) else None

        # Create contour - use transformed coordinates
        cs = ax.contour(
            N_plot, T_plot, Z,
            levels=levels,
            colors=[color],
            linestyles=[linestyle],
            linewidths=[linewidth],
            label=label
        )
        contour_sets.append(cs)

        # Add inline labels if requested
        if plot_params['add_labels']:
            # Create custom label format: "label=value"
            if label is not None:
                # Create a dict mapping each level to "label=value"
                fmt = {level: f"{label}={level}" for level in levels}
                ax.clabel(cs, inline=True, fontsize=plot_params['label_fontsize'], fmt=fmt)
            else:
                # If no label provided, just show the value
                ax.clabel(cs, inline=True, fontsize=plot_params['label_fontsize'])

    # 7. Add labels, legend, grid
    ax.set_xlabel(plot_params['xlabel'])
    ax.set_ylabel(plot_params['ylabel'])
    ax.set_title(plot_params['title'])

    # Set axis scales - manually for log to fix clabel issues
    if use_log_x:
        # Set up log-scale ticks manually
        from matplotlib.ticker import FixedLocator, FuncFormatter
        
        # Determine tick positions in log space
        n_min, n_max = plot_params['n_range']
        log_min, log_max = np.log10(n_min), np.log10(n_max)
        
        # Create major ticks at integer log values
        major_ticks = np.arange(np.floor(log_min), np.ceil(log_max) + 1)
        ax.xaxis.set_major_locator(FixedLocator(major_ticks))
        
        # Format ticks as 10^x
        ax.xaxis.set_major_formatter(FuncFormatter(lambda x, p: f'$10^{{{int(x)}}}$'))
        
        # Add minor ticks
        minor_ticks = []
        for i in range(int(np.floor(log_min)), int(np.ceil(log_max)) + 1):
            minor_ticks.extend([np.log10(j * 10**i) for j in range(2, 10)])
        ax.xaxis.set_minor_locator(FixedLocator(minor_ticks))
        
        # Set limits
        ax.set_xlim(log_min, log_max)
    else:
        ax.set_xscale('linear')
        
    if use_log_y:
        # Set up log-scale ticks manually
        from matplotlib.ticker import FixedLocator, FuncFormatter
        
        # Determine tick positions in log space
        T_min, T_max = plot_params['T_range']
        log_min, log_max = np.log10(T_min), np.log10(T_max)
        
        # Create major ticks at integer log values
        major_ticks = np.arange(np.floor(log_min), np.ceil(log_max) + 1)
        ax.yaxis.set_major_locator(FixedLocator(major_ticks))
        
        # Format ticks as 10^x
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, p: f'$10^{{{int(x)}}}$'))
        
        # Add minor ticks
        minor_ticks = []
        for i in range(int(np.floor(log_min)), int(np.ceil(log_max)) + 1):
            minor_ticks.extend([np.log10(j * 10**i) for j in range(2, 10)])
        ax.yaxis.set_minor_locator(FixedLocator(minor_ticks))
        
        # Set limits
        ax.set_ylim(log_min, log_max)
    else:
        ax.set_yscale('linear')

    if plot_params['grid']:
        ax.grid(True, alpha=0.3, linestyle=':', linewidth=0.5, which='both')

    if plot_params['show_legend'] and plot_params['labels'] is not None:
        # Create legend from labeled contours
        # Note: contour labels work differently, so we create manual legend entries
        from matplotlib.lines import Line2D
        legend_elements = []
        for i, label in enumerate(labels):
            if label is not None:
                color = colors[i % len(colors)]
                linestyle = linestyles[i % len(linestyles)]
                linewidth = linewidths[i % len(linewidths)]
                legend_elements.append(
                    Line2D([0], [0], color=color, linestyle=linestyle,
                           linewidth=linewidth, label=label)
                )
        if legend_elements:
            ax.legend(handles=legend_elements, loc=plot_params['legend_loc'])

    # 8. Save if requested
    if plot_params['save_path'] is not None:
        fig.savefig(plot_params['save_path'], dpi=plot_params['dpi'], bbox_inches='tight')

    # 9. Show if requested
    if plot_params['show_plot']:
        plt.show()

    # 10. Return figure and axes for further customization
    return fig, ax
