"""Tests for main plotting functionality."""

import pytest
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for testing
import matplotlib.pyplot as plt

from designpoint import design_plot


class TestDesignPlotBasic:
    """Basic tests for design_plot function."""

    def test_single_function_basic(self):
        """Test plotting with a single function."""
        def f(n, T, a=1):
            return n + T - a

        fig, ax = design_plot(
            function_list=[f],
            contours=[[0, 1, 2]],
            kwargs_parameters={'a': 5},
            kwargs_plot={'show_plot': False}
        )

        assert fig is not None
        assert ax is not None
        assert isinstance(fig, matplotlib.figure.Figure)
        assert isinstance(ax, matplotlib.axes.Axes)

        # Clean up
        plt.close(fig)

    def test_multiple_functions(self):
        """Test plotting with multiple functions."""
        def f1(n, T):
            return n * T

        def f2(n, T):
            return n**2 + T**2

        fig, ax = design_plot(
            function_list=[f1, f2],
            contours=[[10, 20], [50, 100]],
            kwargs_parameters={},
            kwargs_plot={'show_plot': False}
        )

        assert fig is not None
        assert ax is not None

        # Should have contour collections for both functions
        # Each function has 2 contour levels, so at least 2 collections
        assert len(ax.collections) >= 2

        plt.close(fig)

    def test_empty_kwargs_parameters(self):
        """Test with empty kwargs_parameters."""
        def f(n, T):
            return n + T

        fig, ax = design_plot(
            function_list=[f],
            contours=[[0]],
            kwargs_parameters={},
            kwargs_plot={'show_plot': False}
        )

        assert fig is not None
        plt.close(fig)


class TestDesignPlotCustomization:
    """Tests for plot customization options."""

    def test_custom_ranges(self):
        """Test custom n_range and T_range."""
        def f(n, T):
            return n + T

        fig, ax = design_plot(
            function_list=[f],
            contours=[[10]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (0, 20),
                'T_range': (0, 30),
                'show_plot': False
            }
        )

        assert fig is not None
        plt.close(fig)

    def test_custom_resolution(self):
        """Test custom n_points resolution."""
        def f(n, T):
            return n * T

        fig, ax = design_plot(
            function_list=[f],
            contours=[[10]],
            kwargs_parameters={},
            kwargs_plot={
                'n_points': 50,
                'show_plot': False
            }
        )

        assert fig is not None
        plt.close(fig)

    def test_custom_figure_size(self):
        """Test custom figure size and dpi."""
        def f(n, T):
            return n + T

        fig, ax = design_plot(
            function_list=[f],
            contours=[[0]],
            kwargs_parameters={},
            kwargs_plot={
                'figsize': (12, 10),
                'dpi': 150,
                'show_plot': False
            }
        )

        assert fig.get_figwidth() == 12
        assert fig.get_figheight() == 10
        assert fig.dpi == 150

        plt.close(fig)

    def test_custom_labels(self):
        """Test custom axis labels and title."""
        def f(n, T):
            return n + T

        fig, ax = design_plot(
            function_list=[f],
            contours=[[0]],
            kwargs_parameters={},
            kwargs_plot={
                'xlabel': 'Custom X',
                'ylabel': 'Custom Y',
                'title': 'Custom Title',
                'show_plot': False
            }
        )

        assert ax.get_xlabel() == 'Custom X'
        assert ax.get_ylabel() == 'Custom Y'
        assert ax.get_title() == 'Custom Title'

        plt.close(fig)

    def test_custom_colors_and_styles(self):
        """Test custom colors and line styles."""
        def f1(n, T):
            return n + T

        def f2(n, T):
            return n - T

        fig, ax = design_plot(
            function_list=[f1, f2],
            contours=[[0], [0]],
            kwargs_parameters={},
            kwargs_plot={
                'colors': ['red', 'blue'],
                'linestyles': ['dashed', 'dotted'],
                'linewidths': [2.0, 3.0],
                'show_plot': False
            }
        )

        assert fig is not None
        plt.close(fig)

    def test_with_legend(self):
        """Test plot with legend."""
        def f1(n, T):
            return n + T

        def f2(n, T):
            return n * T

        fig, ax = design_plot(
            function_list=[f1, f2],
            contours=[[0], [0]],
            kwargs_parameters={},
            kwargs_plot={
                'labels': ['Function 1', 'Function 2'],
                'show_legend': True,
                'show_plot': False
            }
        )

        # Check that legend exists
        legend = ax.get_legend()
        assert legend is not None

        plt.close(fig)

    def test_without_legend(self):
        """Test plot without legend."""
        def f(n, T):
            return n + T

        fig, ax = design_plot(
            function_list=[f],
            contours=[[0]],
            kwargs_parameters={},
            kwargs_plot={
                'show_legend': False,
                'show_plot': False
            }
        )

        legend = ax.get_legend()
        assert legend is None

        plt.close(fig)

    def test_grid_option(self):
        """Test grid on/off option."""
        def f(n, T):
            return n + T

        # With grid
        fig1, ax1 = design_plot(
            function_list=[f],
            contours=[[0]],
            kwargs_parameters={},
            kwargs_plot={'grid': True, 'show_plot': False}
        )
        assert fig1 is not None
        plt.close(fig1)

        # Without grid
        fig2, ax2 = design_plot(
            function_list=[f],
            contours=[[0]],
            kwargs_parameters={},
            kwargs_plot={'grid': False, 'show_plot': False}
        )
        assert fig2 is not None
        plt.close(fig2)


class TestDesignPlotValidation:
    """Tests for input validation."""

    def test_mismatched_lengths(self):
        """Test error when function_list and contours have different lengths."""
        def f(n, T):
            return n + T

        with pytest.raises(ValueError, match="same length"):
            design_plot(
                function_list=[f],
                contours=[[0], [1]],  # Too many contour lists
                kwargs_parameters={},
                kwargs_plot={'show_plot': False}
            )

    def test_empty_function_list(self):
        """Test error with empty function_list."""
        with pytest.raises(ValueError, match="cannot be empty"):
            design_plot(
                function_list=[],
                contours=[],
                kwargs_parameters={},
                kwargs_plot={'show_plot': False}
            )

    def test_non_callable_function(self):
        """Test error when function_list contains non-callable."""
        with pytest.raises(TypeError, match="not callable"):
            design_plot(
                function_list=["not a function"],
                contours=[[0]],
                kwargs_parameters={},
                kwargs_plot={'show_plot': False}
            )

    def test_invalid_range(self):
        """Test error with invalid range."""
        def f(n, T):
            return n + T

        with pytest.raises(ValueError, match="min < max"):
            design_plot(
                function_list=[f],
                contours=[[0]],
                kwargs_parameters={},
                kwargs_plot={
                    'n_range': (10, 5),  # Invalid: min > max
                    'show_plot': False
                }
            )

    def test_invalid_n_points(self):
        """Test error with invalid n_points."""
        def f(n, T):
            return n + T

        with pytest.raises(ValueError, match="n_points"):
            design_plot(
                function_list=[f],
                contours=[[0]],
                kwargs_parameters={},
                kwargs_plot={
                    'n_points': 1,  # Invalid: too small
                    'show_plot': False
                }
            )

    def test_empty_contours(self):
        """Test error with empty contour list."""
        def f(n, T):
            return n + T

        with pytest.raises(ValueError, match="cannot be empty"):
            design_plot(
                function_list=[f],
                contours=[[]],  # Empty contour list
                kwargs_parameters={},
                kwargs_plot={'show_plot': False}
            )


class TestDesignPlotFunctionTypes:
    """Tests for different types of functions."""

    def test_vectorized_function(self):
        """Test with vectorized numpy function."""
        def f_vectorized(n, T, a=1):
            return np.sin(n) * np.cos(T) + a

        fig, ax = design_plot(
            function_list=[f_vectorized],
            contours=[[0]],
            kwargs_parameters={'a': 0.5},
            kwargs_plot={'show_plot': False, 'n_points': 50}
        )

        assert fig is not None
        plt.close(fig)

    def test_scalar_function(self):
        """Test with scalar-only function."""
        def f_scalar(n, T, threshold=10):
            # Force scalar behavior
            if n > threshold:
                return n + T
            else:
                return n - T

        fig, ax = design_plot(
            function_list=[f_scalar],
            contours=[[0]],
            kwargs_parameters={'threshold': 50},
            kwargs_plot={'show_plot': False, 'n_points': 30}
        )

        assert fig is not None
        plt.close(fig)

    def test_density_constraint(self):
        """Test realistic density constraint function."""
        def density(n, T, min_density=10):
            return n / T - min_density

        fig, ax = design_plot(
            function_list=[density],
            contours=[[0]],
            kwargs_parameters={'min_density': 10},
            kwargs_plot={
                'n_range': (1, 1000),
                'T_range': (1, 100),
                'show_plot': False
            }
        )

        assert fig is not None
        plt.close(fig)


class TestDesignPlotIntegration:
    """Integration tests for complete workflows."""

    def test_slam_example_workflow(self):
        """Test complete SLAM constraint visualization workflow."""
        # Define SLAM constraints (accept **kwargs to handle shared parameters)
        def density_constraint(n, T, min_density=10, **kwargs):
            return n / T - min_density

        def points_constraint(n, T, max_points=1000, **kwargs):
            return max_points - n

        def time_constraint(n, T, max_time=100, **kwargs):
            return max_time - T

        # Create visualization
        fig, ax = design_plot(
            function_list=[
                density_constraint,
                points_constraint,
                time_constraint
            ],
            contours=[
                [0],
                [0],
                [0]
            ],
            kwargs_parameters={
                'min_density': 10,
                'max_points': 1000,
                'max_time': 100
            },
            kwargs_plot={
                'n_range': (0, 1500),
                'T_range': (0, 150),
                'labels': ['Density', 'Points', 'Time'],
                'colors': ['blue', 'red', 'green'],
                'show_legend': True,
                'show_plot': False
            }
        )

        assert fig is not None
        assert ax is not None

        # Verify plot has expected elements
        assert len(ax.collections) >= 3
        assert ax.get_legend() is not None

        plt.close(fig)

    def test_save_plot(self, tmp_path):
        """Test saving plot to file."""
        def f(n, T):
            return n + T

        save_path = tmp_path / "test_plot.png"

        fig, ax = design_plot(
            function_list=[f],
            contours=[[0]],
            kwargs_parameters={},
            kwargs_plot={
                'save_path': str(save_path),
                'show_plot': False
            }
        )

        # Check that file was created
        assert save_path.exists()
        assert save_path.stat().st_size > 0

        plt.close(fig)

    def test_further_customization(self):
        """Test that returned fig, ax can be further customized."""
        def f(n, T):
            return n + T

        fig, ax = design_plot(
            function_list=[f],
            contours=[[0]],
            kwargs_parameters={},
            kwargs_plot={'show_plot': False}
        )

        # Further customize the plot
        ax.axhline(y=50, color='gray', linestyle='--', label='Reference')
        ax.text(50, 50, 'Test annotation', fontsize=12)
        ax.set_xlim(0, 100)

        # Verify customizations applied
        assert ax.get_xlim() == (0, 100)

        plt.close(fig)
