"""Grid generation and function evaluation utilities for design point search."""

from typing import Callable, Tuple
import numpy as np
import numpy.typing as npt


def create_grid(
    n_range: Tuple[float, float],
    T_range: Tuple[float, float],
    n_points: int = 100,
    xscale: str = 'linear',
    yscale: str = 'linear'
) -> Tuple[npt.NDArray, npt.NDArray]:
    """
    Create 2D meshgrid for contour plotting.

    Parameters
    ----------
    n_range : Tuple[float, float]
        Range for density (n) as (n_min, n_max)
    T_range : Tuple[float, float]
        Range for electron temperature (T) as (T_min, T_max)
    n_points : int, optional
        Number of points per dimension, by default 100
    xscale : str, optional
        Scale for x-axis (n): 'linear' or 'log', by default 'linear'
    yscale : str, optional
        Scale for y-axis (T): 'linear' or 'log', by default 'linear'

    Returns
    -------
    N : ndarray
        2D array of density values from meshgrid
    T : ndarray
        2D array of electron temperature values from meshgrid

    Examples
    --------
    >>> N, T = create_grid((0, 10), (0, 5), n_points=50)
    >>> N.shape
    (50, 50)
    >>> N.min(), N.max()
    (0.0, 10.0)

    >>> # Log scale example
    >>> N, T = create_grid((1, 100), (1, 10), n_points=50, xscale='log')
    >>> N.shape
    (50, 50)
    """
    # Create x-axis (n) values
    if xscale == 'log':
        if n_range[0] <= 0:
            raise ValueError("For log scale, n_range must have positive values (n_min > 0)")
        n = np.logspace(np.log10(n_range[0]), np.log10(n_range[1]), n_points)
    else:
        n = np.linspace(n_range[0], n_range[1], n_points)

    # Create y-axis (T) values
    if yscale == 'log':
        if T_range[0] <= 0:
            raise ValueError("For log scale, T_range must have positive values (T_min > 0)")
        T = np.logspace(np.log10(T_range[0]), np.log10(T_range[1]), n_points)
    else:
        T = np.linspace(T_range[0], T_range[1], n_points)

    N, T_grid = np.meshgrid(n, T)
    return N, T_grid


def evaluate_function_on_grid(
    func: Callable,
    N: npt.NDArray,
    T: npt.NDArray,
    kwargs_parameters: dict
) -> npt.NDArray:
    """
    Evaluate a function over a 2D grid.

    Attempts vectorized evaluation first for performance. If that fails
    (e.g., function doesn't support array inputs), falls back to
    element-wise evaluation.

    Parameters
    ----------
    func : Callable
        Function with signature func(n, T, **kwargs) -> float where
        n is density and T is electron temperature.
        Should accept scalar or array inputs
    N : ndarray
        2D meshgrid array of density values
    T : ndarray
        2D meshgrid array of electron temperature values
    kwargs_parameters : dict
        Dictionary of parameters to pass to func

    Returns
    -------
    Z : ndarray
        2D array of function values, same shape as N and T

    Examples
    --------
    >>> def f(n, T, a=1): return n + T + a
    >>> N, T = create_grid((0, 10), (0, 10), n_points=10)
    >>> Z = evaluate_function_on_grid(f, N, T, {'a': 5})
    >>> Z.shape == N.shape
    True
    """
    try:
        # Try vectorized evaluation (fast)
        Z = func(N, T, **kwargs_parameters)
        # Ensure result is an array of correct shape
        if not isinstance(Z, np.ndarray) or Z.shape != N.shape:
            raise ValueError("Vectorized function must return array of same shape as input")
        return Z
    except (TypeError, AttributeError, ValueError):
        # Fall back to element-wise evaluation (compatible)
        Z = np.zeros_like(N)
        for i in range(N.shape[0]):
            for j in range(N.shape[1]):
                Z[i, j] = func(N[i, j], T[i, j], **kwargs_parameters)
        return Z
