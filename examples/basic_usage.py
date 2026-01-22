"""
Basic example of using design_plot for SLAM constraint visualization.

This example demonstrates how to use the design_plot function to visualize
various SLAM design space constraints including density, total points, and time.
"""

import numpy as np
from designpoint import design_plot


# Define constraint functions for SLAM design space
def density_constraint(n, T, min_density=10, **kwargs):
    """
    Points per unit time must exceed minimum density.

    Parameters
    ----------
    n : float or ndarray
        Number of points
    T : float or ndarray
        Time duration
    min_density : float
        Minimum required density (points per unit time)
    **kwargs : dict
        Additional parameters (ignored)

    Returns
    -------
    float or ndarray
        Constraint value (0 at boundary, positive when satisfied)
    """
    return n / T - min_density


def total_points_constraint(n, T, max_points=1000, **kwargs):
    """
    Total points must not exceed maximum.

    Parameters
    ----------
    n : float or ndarray
        Number of points
    T : float or ndarray
        Time duration (unused but required for signature)
    max_points : float
        Maximum allowed points
    **kwargs : dict
        Additional parameters (ignored)

    Returns
    -------
    float or ndarray
        Constraint value (0 at boundary, negative when violated)
    """
    return max_points - n


def time_constraint(n, T, max_time=100, **kwargs):
    """
    Total time must not exceed maximum.

    Parameters
    ----------
    n : float or ndarray
        Number of points (unused but required for signature)
    T : float or ndarray
        Time duration
    max_time : float
        Maximum allowed time
    **kwargs : dict
        Additional parameters (ignored)

    Returns
    -------
    float or ndarray
        Constraint value (0 at boundary, negative when violated)
    """
    return max_time - T


def computational_constraint(n, T, compute_per_point=0.05, **kwargs):
    """
    Computational budget: processing time per point times number of points
    must not exceed total time.

    Parameters
    ----------
    n : float or ndarray
        Number of points
    T : float or ndarray
        Time duration
    compute_per_point : float
        Computation time per point
    **kwargs : dict
        Additional parameters (ignored)

    Returns
    -------
    float or ndarray
        Constraint value (0 at boundary, negative when violated)
    """
    return T - n * compute_per_point


if __name__ == "__main__":
    print("SLAM Design Point Search - Basic Example")
    print("=" * 50)

    # Example 1: Single constraint
    print("\nExample 1: Single density constraint")
    print("-" * 50)

    fig1, ax1 = design_plot(
        function_list=[density_constraint],
        contours=[[0]],  # Zero level = constraint boundary
        kwargs_parameters={'min_density': 10},
        kwargs_plot={
            'n_range': (0, 1500),
            'T_range': (0, 150),
            'xlabel': 'Number of points (n)',
            'ylabel': 'Time (T)',
            'title': 'SLAM Density Constraint (n/T ≥ 10)',
            'labels': ['Density = 10'],
            'colors': ['blue'],
            'show_plot': False,  # Don't show yet
        }
    )
    print("Created single constraint plot")

    # Example 2: Multiple constraints
    print("\nExample 2: Multiple SLAM constraints")
    print("-" * 50)

    fig2, ax2 = design_plot(
        function_list=[
            density_constraint,
            total_points_constraint,
            time_constraint,
            computational_constraint
        ],
        contours=[
            [0],      # Density boundary
            [0],      # Points boundary
            [0],      # Time boundary
            [0]       # Computation boundary
        ],
        kwargs_parameters={
            'min_density': 10,
            'max_points': 1000,
            'max_time': 100,
            'compute_per_point': 0.05
        },
        kwargs_plot={
            'n_range': (0, 1500),
            'T_range': (0, 150),
            'xlabel': 'Number of points (n)',
            'ylabel': 'Time (T)',
            'title': 'SLAM Design Space - Multiple Constraints',
            'labels': [
                'Density ≥ 10',
                'Points ≤ 1000',
                'Time ≤ 100',
                'Computation feasible'
            ],
            'colors': ['blue', 'red', 'green', 'orange'],
            'linestyles': ['solid', 'dashed', 'dotted', 'dashdot'],
            'linewidths': [2.0, 2.0, 2.0, 2.0],
            'show_legend': True,
            'show_plot': False,  # Don't show yet
        }
    )
    print("Created multi-constraint plot")

    # Add feasible region annotation
    ax2.text(
        500, 50, 'Feasible\nRegion',
        fontsize=14, fontweight='bold',
        ha='center', va='center',
        bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.3)
    )

    # Example 3: Multiple contour levels per function
    print("\nExample 3: Multiple contour levels")
    print("-" * 50)

    fig3, ax3 = design_plot(
        function_list=[
            density_constraint,
            total_points_constraint
        ],
        contours=[
            [0, 5, 15, 20],  # Multiple density levels
            [0, 500, 1000, 1500]  # Multiple point limits
        ],
        kwargs_parameters={
            'min_density': 10,
            'max_points': 1000
        },
        kwargs_plot={
            'n_range': (0, 2000),
            'T_range': (0, 200),
            'xlabel': 'Number of points (n)',
            'ylabel': 'Time (T)',
            'title': 'SLAM Constraints - Multiple Contour Levels',
            'labels': ['Density contours', 'Point limit contours'],
            'colors': ['blue', 'red'],
            'linestyles': ['solid', 'dashed'],
            'add_labels': True,  # Add inline contour labels
            'label_fontsize': 10,
            'show_legend': True,
            'show_plot': False,  # Don't show yet
        }
    )
    print("Created multi-level contour plot")

    # Show all plots
    print("\n" + "=" * 50)
    print("Displaying all plots...")
    print("Close the plot windows to continue.")
    import matplotlib.pyplot as plt
    plt.show()

    print("\nExample completed successfully!")
    print("\nTo save plots, use the 'save_path' parameter in kwargs_plot:")
    print("  kwargs_plot={'save_path': 'my_plot.png', ...}")
