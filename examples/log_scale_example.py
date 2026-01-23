"""
Example demonstrating log scale plotting feature.

This example shows how to use the log scale feature for x and y axes,
which is particularly useful when dealing with:
- Wide range of values (e.g., 0.1 to 10000)
- Power law relationships
- Exponential relationships
- SLAM parameters that span multiple orders of magnitude
"""

import numpy as np
from designpoint import design_plot


def power_law_constraint(n, T, alpha=2.0, **kwargs):
    """
    Power law constraint: n * T^2 = alpha

    This appears as a straight line in log-log plot.
    """
    return n * T**2 - alpha


def exponential_constraint(n, T, beta=10.0, **kwargs):
    """
    Linear constraint in log space: n = beta * T

    This appears as a straight line with slope 1 in log-log plot.
    """
    return n - beta * T


def inverse_constraint(n, T, gamma=100.0, **kwargs):
    """
    Inverse relationship: n * T = gamma

    This is a hyperbola, appears as a straight line with slope -1 in log-log plot.
    """
    return n * T - gamma


def fusion_power_density(n, T, P_threshold=10.0, **kwargs):
    """
    Fusion power density constraint: P ~ n^2 * T^2

    Represents fusion power density scaling.
    """
    P = n**2 * T**2 / 1e6  # Normalized power density
    return P - P_threshold


if __name__ == "__main__":
    print("=" * 80)
    print("Log Scale Plotting Examples")
    print("=" * 80)

    # Example 1: Linear scale (for comparison)
    print("\n1. Standard Linear Scale (for comparison)")
    print("-" * 80)
    fig1, ax1 = design_plot(
        function_list=[power_law_constraint],
        contours=[[1, 5, 10, 20, 50]],
        kwargs_parameters={'alpha': 10},
        kwargs_plot={
            'n_range': (1, 100),
            'T_range': (1, 20),
            'xscale': 'linear',  # Default
            'yscale': 'linear',  # Default
            'title': 'Power Law Constraint (Linear Scale)',
            'labels': ['n·T² = α'],
            'colors': ['blue'],
            'grid': True,
            'show_plot': False,
            'save_path': 'log_scale_example_1_linear.png'
        }
    )
    print("✓ Saved: log_scale_example_1_linear.png")
    print("  Note: Contours are curved in linear scale")

    # Example 2: Log-log scale - power law becomes linear
    print("\n2. Log-Log Scale for Power Law")
    print("-" * 80)
    fig2, ax2 = design_plot(
        function_list=[power_law_constraint],
        contours=[[1, 5, 10, 20, 50]],
        kwargs_parameters={'alpha': 10},
        kwargs_plot={
            'n_range': (1, 1000),
            'T_range': (0.1, 100),
            'xscale': 'log',
            'yscale': 'log',
            'title': 'Power Law Constraint (Log-Log Scale)',
            'xlabel': 'Density n (log scale)',
            'ylabel': 'Temperature T (log scale)',
            'labels': ['n·T² = α'],
            'colors': ['blue'],
            'grid': True,
            'show_plot': False,
            'save_path': 'log_scale_example_2_loglog.png'
        }
    )
    print("✓ Saved: log_scale_example_2_loglog.png")
    print("  Note: Grid spacing is logarithmic")
    print("  Note: Can visualize wide range (0.1 to 1000)")

    # Example 3: Multiple constraints in log-log space
    print("\n3. Multiple Constraints (Log-Log Scale)")
    print("-" * 80)
    fig3, ax3 = design_plot(
        function_list=[
            power_law_constraint,
            exponential_constraint,
            inverse_constraint
        ],
        contours=[
            [10, 50, 100],      # Power law levels
            [100, 500, 1000],   # Linear levels
            [100, 500, 1000]    # Inverse levels
        ],
        kwargs_parameters={
            'alpha': 10,
            'beta': 5,
            'gamma': 100
        },
        kwargs_plot={
            'n_range': (1, 10000),
            'T_range': (0.1, 1000),
            'xscale': 'log',
            'yscale': 'log',
            'title': 'Multiple Constraints in Log-Log Space',
            'xlabel': 'Density n (log scale)',
            'ylabel': 'Temperature T (log scale)',
            'labels': [
                'Power Law: n·T² = α',
                'Linear: n = β·T',
                'Inverse: n·T = γ'
            ],
            'colors': ['blue', 'red', 'green'],
            'linestyles': ['solid', 'dashed', 'dashdot'],
            'grid': True,
            'show_plot': False,
            'save_path': 'log_scale_example_3_multiple.png'
        }
    )
    print("✓ Saved: log_scale_example_3_multiple.png")
    print("  Note: Multiple constraints clearly visible")
    print("  Note: Wide parameter space covered")

    # Example 4: SLAM-relevant example with fusion power
    print("\n4. SLAM Fusion Power Density (Log-Log Scale)")
    print("-" * 80)
    fig4, ax4 = design_plot(
        function_list=[fusion_power_density, power_law_constraint],
        contours=[
            [1, 5, 10, 20],    # Power density thresholds
            [10, 50, 100]      # Beta limit contours
        ],
        kwargs_parameters={
            'P_threshold': 5,
            'alpha': 10
        },
        kwargs_plot={
            'n_range': (10, 10000),
            'T_range': (1, 100),
            'xscale': 'log',
            'yscale': 'log',
            'title': 'SLAM Design Space: Fusion Power and Beta Limit',
            'xlabel': 'Density n (10²⁰ m⁻³) [log scale]',
            'ylabel': 'Temperature T (keV) [log scale]',
            'labels': [
                'Fusion Power Density',
                'Beta Limit'
            ],
            'colors': ['red', 'blue'],
            'linestyles': ['solid', 'dashed'],
            'linewidths': [2, 1.5],
            'grid': True,
            'show_plot': False,
            'save_path': 'log_scale_example_4_slam.png'
        }
    )
    print("✓ Saved: log_scale_example_4_slam.png")
    print("  Note: Realistic SLAM parameter ranges")
    print("  Note: Power density scales as n²·T²")

    # Example 5: Semi-log plot (log x, linear y)
    print("\n5. Semi-Log Plot (X-axis only)")
    print("-" * 80)
    fig5, ax5 = design_plot(
        function_list=[exponential_constraint],
        contours=[[10, 50, 100, 500]],
        kwargs_parameters={'beta': 5},
        kwargs_plot={
            'n_range': (1, 10000),
            'T_range': (0, 100),
            'xscale': 'log',
            'yscale': 'linear',
            'title': 'Semi-Log Plot (Log X, Linear Y)',
            'xlabel': 'Density n (log scale)',
            'ylabel': 'Temperature T (linear scale)',
            'labels': ['n = β·T'],
            'colors': ['purple'],
            'grid': True,
            'show_plot': False,
            'save_path': 'log_scale_example_5_semilog.png'
        }
    )
    print("✓ Saved: log_scale_example_5_semilog.png")
    print("  Note: Only x-axis is logarithmic")
    print("  Note: Useful when only one variable spans orders of magnitude")

    # Example 6: Wide range demonstration
    print("\n6. Extreme Range (6 orders of magnitude)")
    print("-" * 80)
    fig6, ax6 = design_plot(
        function_list=[power_law_constraint, fusion_power_density],
        contours=[[1, 10, 100, 1000], [1, 10, 100]],
        kwargs_parameters={'alpha': 100, 'P_threshold': 10},
        kwargs_plot={
            'n_range': (0.1, 100000),
            'T_range': (0.01, 1000),
            'xscale': 'log',
            'yscale': 'log',
            'title': 'Wide Parameter Range (6 Orders of Magnitude)',
            'xlabel': 'Density n (log scale)',
            'ylabel': 'Temperature T (log scale)',
            'labels': ['Beta Constraint', 'Fusion Power'],
            'colors': ['blue', 'red'],
            'n_points': 200,  # Higher resolution for wide range
            'grid': True,
            'show_plot': False,
            'save_path': 'log_scale_example_6_wide_range.png'
        }
    )
    print("✓ Saved: log_scale_example_6_wide_range.png")
    print("  Note: 6 orders of magnitude on each axis")
    print("  Note: Higher resolution (n_points=200) for accuracy")

    print("\n" + "=" * 80)
    print("Summary")
    print("=" * 80)
    print("\nLog scale features:")
    print("  • Use 'xscale': 'log' for logarithmic x-axis")
    print("  • Use 'yscale': 'log' for logarithmic y-axis")
    print("  • Grid automatically uses logarithmic spacing")
    print("  • Ideal for wide parameter ranges (multiple orders of magnitude)")
    print("  • Power law relationships appear as straight lines in log-log plots")
    print("  • Range must have positive values (n_min > 0, T_min > 0)")
    print("\nUse cases:")
    print("  • SLAM parameter scans over wide ranges")
    print("  • Fusion power density (scales as n²·T²)")
    print("  • Beta limit constraints (β_N ~ n/T²)")
    print("  • Any physical quantities spanning orders of magnitude")
    print("\n✅ All examples completed successfully!")
