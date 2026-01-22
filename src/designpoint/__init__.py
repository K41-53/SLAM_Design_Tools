"""Design point search and visualization for SLAM constraints.

This package provides tools for visualizing 2D contours of constraint functions
in the design space of SLAM (Simultaneous Localization and Mapping) systems.
The plots show density (n) on the x-axis and electron temperature (T) on the y-axis.

Main function:
    design_plot: Create 2D contour plots of multiple constraint functions

Example:
    >>> from designpoint import design_plot
    >>> def constraint(n, T, threshold=10, **kwargs):
    ...     return n / T - threshold
    >>> fig, ax = design_plot(
    ...     function_list=[constraint],
    ...     contours=[[0]],
    ...     kwargs_parameters={'threshold': 10},
    ...     kwargs_plot={'n_range': (0, 1000), 'T_range': (0, 100)}
    ... )
"""

from .plotting import design_plot

__version__ = "0.1.0"
__all__ = ['design_plot']
