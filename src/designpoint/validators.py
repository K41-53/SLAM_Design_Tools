"""Input validation utilities for design_plot function."""

from typing import List, Callable, Tuple


def validate_inputs(
    function_list: List[Callable],
    contours: List[List[float]],
    kwargs_plot: dict
) -> None:
    """
    Validate inputs to design_plot function.

    Parameters
    ----------
    function_list : List[Callable]
        List of functions to plot
    contours : List[List[float]]
        List of contour levels for each function
    kwargs_plot : dict
        Plotting configuration parameters

    Raises
    ------
    ValueError
        If validation fails
    TypeError
        If inputs have wrong type
    """
    # Check that function_list and contours have matching lengths
    if len(function_list) != len(contours):
        raise ValueError(
            f"function_list and contours must have same length. "
            f"Got {len(function_list)} functions and {len(contours)} contour lists."
        )

    # Check that function_list is not empty
    if len(function_list) == 0:
        raise ValueError("function_list cannot be empty")

    # Check that all items in function_list are callable
    for i, func in enumerate(function_list):
        if not callable(func):
            raise TypeError(f"function_list[{i}] is not callable: {type(func)}")

    # Check that all items in contours are lists/tuples
    for i, contour_levels in enumerate(contours):
        if not isinstance(contour_levels, (list, tuple)):
            raise TypeError(
                f"contours[{i}] must be a list or tuple, got {type(contour_levels)}"
            )
        if len(contour_levels) == 0:
            raise ValueError(f"contours[{i}] cannot be empty")

    # Validate ranges if provided
    if 'n_range' in kwargs_plot:
        _validate_range(kwargs_plot['n_range'], 'n_range')

    if 'T_range' in kwargs_plot:
        _validate_range(kwargs_plot['T_range'], 'T_range')

    # Validate n_points if provided
    if 'n_points' in kwargs_plot:
        n_points = kwargs_plot['n_points']
        if not isinstance(n_points, int) or n_points < 2:
            raise ValueError(f"n_points must be an integer >= 2, got {n_points}")

    # Validate xscale if provided
    if 'xscale' in kwargs_plot:
        xscale = kwargs_plot['xscale']
        if xscale not in ['linear', 'log']:
            raise ValueError(f"xscale must be 'linear' or 'log', got '{xscale}'")
        # Check that n_range is positive if log scale
        if xscale == 'log' and 'n_range' in kwargs_plot:
            if kwargs_plot['n_range'][0] <= 0:
                raise ValueError("For log scale, n_range must have positive values (n_min > 0)")

    # Validate yscale if provided
    if 'yscale' in kwargs_plot:
        yscale = kwargs_plot['yscale']
        if yscale not in ['linear', 'log']:
            raise ValueError(f"yscale must be 'linear' or 'log', got '{yscale}'")
        # Check that T_range is positive if log scale
        if yscale == 'log' and 'T_range' in kwargs_plot:
            if kwargs_plot['T_range'][0] <= 0:
                raise ValueError("For log scale, T_range must have positive values (T_min > 0)")


def _validate_range(range_val: Tuple[float, float], name: str) -> None:
    """
    Validate a range tuple.

    Parameters
    ----------
    range_val : Tuple[float, float]
        Range as (min, max)
    name : str
        Name of the range for error messages

    Raises
    ------
    ValueError
        If range is invalid
    TypeError
        If range has wrong type
    """
    if not isinstance(range_val, (tuple, list)) or len(range_val) != 2:
        raise TypeError(f"{name} must be a tuple/list of length 2, got {type(range_val)}")

    min_val, max_val = range_val

    # Check that values are numeric
    try:
        min_val = float(min_val)
        max_val = float(max_val)
    except (ValueError, TypeError):
        raise TypeError(f"{name} values must be numeric, got ({type(min_val)}, {type(max_val)})")

    # Check that min < max
    if min_val >= max_val:
        raise ValueError(f"{name} must have min < max, got ({min_val}, {max_val})")
