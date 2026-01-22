"""
Basic example of using design_plot for SLAM constraint visualization.

This example demonstrates how to use the design_plot function to visualize
SLAM design space constraints. The plots show density (n) vs electron temperature (T)
with various physics constraints like beta limits, density limits, etc.
"""

import numpy as np
from designpoint import design_plot


# Define constraint functions for SLAM design space
def beta_limit(n, T, beta_N=0.03, **kwargs):
    """
    Normalized beta constraint.

    Beta is the ratio of plasma pressure to magnetic pressure: β = nT/B².
    The normalized beta β_N ≈ n/T² for a given magnetic field configuration.

    Parameters
    ----------
    n : float or ndarray
        Plasma density (m⁻³)
    T : float or ndarray
        Electron temperature (keV)
    beta_N : float
        Normalized beta limit
    **kwargs : dict
        Additional parameters (ignored)

    Returns
    -------
    float or ndarray
        Constraint value (0 at boundary, negative when violated)
    """
    return beta_N - n / T**2


def density_upper_limit(n, T, n_max=1e21, **kwargs):
    """
    Maximum density constraint.

    Parameters
    ----------
    n : float or ndarray
        Plasma density (m⁻³)
    T : float or ndarray
        Electron temperature (keV, unused but required for signature)
    n_max : float
        Maximum allowed density (m⁻³)
    **kwargs : dict
        Additional parameters (ignored)

    Returns
    -------
    float or ndarray
        Constraint value (0 at boundary, negative when violated)
    """
    return n_max - n


def temperature_lower_limit(n, T, T_min=5, **kwargs):
    """
    Minimum temperature constraint.

    Parameters
    ----------
    n : float or ndarray
        Plasma density (m⁻³, unused but required for signature)
    T : float or ndarray
        Electron temperature (keV)
    T_min : float
        Minimum required temperature (keV)
    **kwargs : dict
        Additional parameters (ignored)

    Returns
    -------
    float or ndarray
        Constraint value (0 at boundary, negative when violated)
    """
    return T - T_min


def fusion_power_density(n, T, P_min=1e6, **kwargs):
    """
    Minimum fusion power density constraint.

    Fusion power density scales approximately as P ~ n²T² for DT fusion
    (simplified for demonstration purposes).

    Parameters
    ----------
    n : float or ndarray
        Plasma density (m⁻³)
    T : float or ndarray
        Electron temperature (keV)
    P_min : float
        Minimum required power density (arbitrary units)
    **kwargs : dict
        Additional parameters (ignored)

    Returns
    -------
    float or ndarray
        Constraint value (0 at boundary, negative when violated)
    """
    # Simplified power density: P ~ n²T²
    P = (n / 1e20)**2 * T**2
    return P - P_min


if __name__ == "__main__":
    print("SLAM Design Point Search - Basic Example")
    print("=" * 50)
    print("Variables: n = density (m⁻³), T = electron temperature (keV)")
    print("=" * 50)

    # Example 1: Single constraint
    print("\nExample 1: Single beta constraint")
    print("-" * 50)

    fig1, ax1 = design_plot(
        function_list=[beta_limit],
        contours=[[0]],  # Zero level = constraint boundary
        kwargs_parameters={'beta_N': 0.03},
        kwargs_plot={
            'n_range': (1e19, 1e21),
            'T_range': (1, 100),
            'title': 'SLAM Beta Limit (β_N = 0.03)',
            'labels': ['Beta limit'],
            'colors': ['blue'],
            'show_plot': False,  # Don't show yet
        }
    )
    print("Created single beta constraint plot")

    # Example 2: Multiple constraints
    print("\nExample 2: Multiple SLAM constraints")
    print("-" * 50)

    fig2, ax2 = design_plot(
        function_list=[
            beta_limit,
            density_upper_limit,
            temperature_lower_limit,
            fusion_power_density
        ],
        contours=[
            [0],      # Beta limit boundary
            [0],      # Density limit boundary
            [0],      # Temperature limit boundary
            [0]       # Power density boundary
        ],
        kwargs_parameters={
            'beta_N': 0.03,
            'n_max': 8e20,
            'T_min': 5,
            'P_min': 1e6
        },
        kwargs_plot={
            'n_range': (1e19, 1e21),
            'T_range': (1, 100),
            'title': 'SLAM Operating Space - Multiple Constraints',
            'labels': [
                'Beta limit (β_N ≤ 0.03)',
                'Density limit (n ≤ 8×10²⁰ m⁻³)',
                'Temperature limit (T ≥ 5 keV)',
                'Power density (P ≥ 10⁶)'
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
        4e20, 20, 'Feasible\nRegion',
        fontsize=14, fontweight='bold',
        ha='center', va='center',
        bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.3)
    )

    # Example 3: Multiple contour levels per function
    print("\nExample 3: Multiple beta contour levels")
    print("-" * 50)

    fig3, ax3 = design_plot(
        function_list=[
            beta_limit,
            density_upper_limit
        ],
        contours=[
            [0, 0.01, 0.02, 0.03],  # Multiple beta levels
            [0, 5e20, 8e20]          # Multiple density limits
        ],
        kwargs_parameters={
            'beta_N': 0.03,
            'n_max': 8e20
        },
        kwargs_plot={
            'n_range': (1e19, 1e21),
            'T_range': (1, 100),
            'title': 'SLAM Constraints - Multiple Contour Levels',
            'labels': ['Beta contours', 'Density limits'],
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
    print("\nKey points:")
    print("- n represents plasma density (m⁻³)")
    print("- T represents electron temperature (keV)")
    print("- Constraints define feasible operating regions")
    print("- Multiple constraints can be overlaid to find viable design points")
    print("\nTo save plots, use the 'save_path' parameter in kwargs_plot:")
    print("  kwargs_plot={'save_path': 'my_plot.png', ...}")
