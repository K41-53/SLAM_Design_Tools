"""Tests for log scale plotting functionality."""

import pytest
import numpy as np
from matplotlib.figure import Figure

from designpoint import design_plot
from designpoint.grid import create_grid


class TestLogScaleGrid:
    """Test log scale grid generation."""

    def test_linear_grid_default(self):
        """Test that default grid is linear."""
        N, T = create_grid((1, 10), (1, 5), n_points=10)
        # Check that spacing is uniform (linear)
        n_values = N[0, :]
        spacings = np.diff(n_values)
        assert np.allclose(spacings, spacings[0]), "Linear grid should have uniform spacing"

    def test_log_grid_xscale(self):
        """Test log scale grid for x-axis."""
        N, T = create_grid((1, 100), (1, 10), n_points=10, xscale='log')
        # Check that x-values are logarithmically spaced
        n_values = N[0, :]
        log_spacings = np.diff(np.log10(n_values))
        assert np.allclose(log_spacings, log_spacings[0]), "Log grid should have uniform log spacing"

    def test_log_grid_yscale(self):
        """Test log scale grid for y-axis."""
        N, T = create_grid((1, 10), (1, 100), n_points=10, yscale='log')
        # Check that y-values are logarithmically spaced
        T_values = T[:, 0]
        log_spacings = np.diff(np.log10(T_values))
        assert np.allclose(log_spacings, log_spacings[0]), "Log grid should have uniform log spacing"

    def test_log_grid_both_axes(self):
        """Test log scale grid for both axes."""
        N, T = create_grid((1, 100), (1, 100), n_points=10, xscale='log', yscale='log')
        # Check both axes
        n_values = N[0, :]
        T_values = T[:, 0]
        log_n_spacings = np.diff(np.log10(n_values))
        log_T_spacings = np.diff(np.log10(T_values))
        assert np.allclose(log_n_spacings, log_n_spacings[0])
        assert np.allclose(log_T_spacings, log_T_spacings[0])

    def test_log_grid_range_coverage(self):
        """Test that log grid covers the specified range."""
        n_range = (1, 1000)
        T_range = (0.1, 100)
        N, T = create_grid(n_range, T_range, n_points=20, xscale='log', yscale='log')

        assert np.isclose(N.min(), n_range[0]), "Min n should match range"
        assert np.isclose(N.max(), n_range[1]), "Max n should match range"
        assert np.isclose(T.min(), T_range[0]), "Min T should match range"
        assert np.isclose(T.max(), T_range[1]), "Max T should match range"

    def test_log_grid_invalid_range_zero(self):
        """Test that log grid raises error for zero in range."""
        with pytest.raises(ValueError, match="positive values"):
            create_grid((0, 10), (1, 10), xscale='log')

    def test_log_grid_invalid_range_negative(self):
        """Test that log grid raises error for negative values in range."""
        with pytest.raises(ValueError, match="positive values"):
            create_grid((-1, 10), (1, 10), xscale='log')


class TestLogScalePlotting:
    """Test log scale plotting functionality."""

    def test_xscale_log(self, tmp_path):
        """Test plotting with x-axis in log scale."""
        def func(n, T):
            return n * T

        fig, ax = design_plot(
            function_list=[func],
            contours=[[10, 50, 100]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (1, 1000),
                'T_range': (1, 10),
                'xscale': 'log',
                'show_plot': False,
            }
        )

        assert isinstance(fig, Figure)
        # Check that x-axis has log-scale formatting (10^x notation)
        x_labels = [label.get_text() for label in ax.get_xticklabels()]
        assert any('10^' in label or '$10^' in label for label in x_labels), "X-axis should have log-scale formatting"
        assert ax.get_yscale() == 'linear'

    def test_yscale_log(self, tmp_path):
        """Test plotting with y-axis in log scale."""
        def func(n, T):
            return n * T

        fig, ax = design_plot(
            function_list=[func],
            contours=[[10, 50, 100]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (1, 100),
                'T_range': (1, 100),
                'yscale': 'log',
                'show_plot': False,
            }
        )

        assert isinstance(fig, Figure)
        assert ax.get_xscale() == 'linear'
        # Check that y-axis has log-scale formatting (10^x notation)
        y_labels = [label.get_text() for label in ax.get_yticklabels()]
        assert any('10^' in label or '$10^' in label for label in y_labels), "Y-axis should have log-scale formatting"

    def test_both_axes_log(self, tmp_path):
        """Test plotting with both axes in log scale."""
        def func(n, T):
            return n * T

        fig, ax = design_plot(
            function_list=[func],
            contours=[[10, 50, 100]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (1, 1000),
                'T_range': (0.1, 100),
                'xscale': 'log',
                'yscale': 'log',
                'show_plot': False,
            }
        )

        assert isinstance(fig, Figure)
        # Check that both axes have log-scale formatting (10^x notation)
        x_labels = [label.get_text() for label in ax.get_xticklabels()]
        y_labels = [label.get_text() for label in ax.get_yticklabels()]
        assert any('10^' in label or '$10^' in label for label in x_labels), "X-axis should have log-scale formatting"
        assert any('10^' in label or '$10^' in label for label in y_labels), "Y-axis should have log-scale formatting"

    def test_log_scale_with_grid(self):
        """Test that grid is displayed with log scale."""
        def func(n, T):
            return n * T

        fig, ax = design_plot(
            function_list=[func],
            contours=[[10]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (1, 100),
                'T_range': (1, 100),
                'xscale': 'log',
                'yscale': 'log',
                'grid': True,
                'show_plot': False,
            }
        )

        # Check that grid is enabled
        assert ax.xaxis.get_gridlines()[0].get_visible() or ax.yaxis.get_gridlines()[0].get_visible()

    def test_log_scale_with_multiple_functions(self):
        """Test log scale with multiple functions."""
        def func1(n, T, **kwargs):
            return n * T

        def func2(n, T, **kwargs):
            return n**2 + T**2

        fig, ax = design_plot(
            function_list=[func1, func2],
            contours=[[10, 50], [100, 500]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (1, 1000),
                'T_range': (1, 1000),
                'xscale': 'log',
                'yscale': 'log',
                'labels': ['Product', 'Sum of Squares'],
                'show_plot': False,
            }
        )

        assert isinstance(fig, Figure)
        # Check that both axes have log-scale formatting (10^x notation)
        x_labels = [label.get_text() for label in ax.get_xticklabels()]
        y_labels = [label.get_text() for label in ax.get_yticklabels()]
        assert any('10^' in label or '$10^' in label for label in x_labels), "X-axis should have log-scale formatting"
        assert any('10^' in label or '$10^' in label for label in y_labels), "Y-axis should have log-scale formatting"

    def test_log_scale_save(self, tmp_path):
        """Test saving plot with log scale."""
        def func(n, T):
            return n * T

        save_path = tmp_path / "log_scale_plot.png"

        fig, ax = design_plot(
            function_list=[func],
            contours=[[10]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (1, 100),
                'T_range': (1, 100),
                'xscale': 'log',
                'yscale': 'log',
                'show_plot': False,
                'save_path': str(save_path),
            }
        )

        assert save_path.exists()
        # Check that both axes have log-scale formatting (10^x notation)
        x_labels = [label.get_text() for label in ax.get_xticklabels()]
        y_labels = [label.get_text() for label in ax.get_yticklabels()]
        assert any('10^' in label or '$10^' in label for label in x_labels), "X-axis should have log-scale formatting"
        assert any('10^' in label or '$10^' in label for label in y_labels), "Y-axis should have log-scale formatting"


class TestLogScaleValidation:
    """Test validation for log scale parameters."""

    def test_invalid_xscale_value(self):
        """Test that invalid xscale value raises error."""
        def func(n, T):
            return n * T

        with pytest.raises(ValueError, match="xscale must be 'linear' or 'log'"):
            design_plot(
                function_list=[func],
                contours=[[10]],
                kwargs_parameters={},
                kwargs_plot={
                    'xscale': 'invalid',
                    'show_plot': False,
                }
            )

    def test_invalid_yscale_value(self):
        """Test that invalid yscale value raises error."""
        def func(n, T):
            return n * T

        with pytest.raises(ValueError, match="yscale must be 'linear' or 'log'"):
            design_plot(
                function_list=[func],
                contours=[[10]],
                kwargs_parameters={},
                kwargs_plot={
                    'yscale': 'invalid',
                    'show_plot': False,
                }
            )

    def test_log_scale_with_zero_range(self):
        """Test that log scale with zero in range raises error."""
        def func(n, T):
            return n * T

        with pytest.raises(ValueError, match="positive values"):
            design_plot(
                function_list=[func],
                contours=[[10]],
                kwargs_parameters={},
                kwargs_plot={
                    'n_range': (0, 10),
                    'xscale': 'log',
                    'show_plot': False,
                }
            )

    def test_log_scale_with_negative_range(self):
        """Test that log scale with negative values raises error."""
        def func(n, T):
            return n * T

        with pytest.raises(ValueError, match="positive values"):
            design_plot(
                function_list=[func],
                contours=[[10]],
                kwargs_parameters={},
                kwargs_plot={
                    'T_range': (-1, 10),
                    'yscale': 'log',
                    'show_plot': False,
                }
            )


class TestLogScaleEdgeCases:
    """Test edge cases for log scale functionality."""

    def test_wide_range_log_scale(self):
        """Test log scale with very wide range."""
        def func(n, T):
            return n * T

        fig, ax = design_plot(
            function_list=[func],
            contours=[[1, 10, 100, 1000, 10000]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (0.001, 10000),
                'T_range': (0.001, 10000),
                'xscale': 'log',
                'yscale': 'log',
                'n_points': 50,
                'show_plot': False,
            }
        )

        # Check that both axes have log-scale formatting (10^x notation)
        x_labels = [label.get_text() for label in ax.get_xticklabels()]
        y_labels = [label.get_text() for label in ax.get_yticklabels()]
        assert any('10^' in label or '$10^' in label for label in x_labels), "X-axis should have log-scale formatting"
        assert any('10^' in label or '$10^' in label for label in y_labels), "Y-axis should have log-scale formatting"

    def test_narrow_range_log_scale(self):
        """Test log scale with narrow range."""
        def func(n, T):
            return n * T

        fig, ax = design_plot(
            function_list=[func],
            contours=[[5, 10]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (1, 10),
                'T_range': (1, 10),
                'xscale': 'log',
                'yscale': 'log',
                'show_plot': False,
            }
        )

        # Check that both axes have log-scale formatting (10^x notation)
        x_labels = [label.get_text() for label in ax.get_xticklabels()]
        y_labels = [label.get_text() for label in ax.get_yticklabels()]
        assert any('10^' in label or '$10^' in label for label in x_labels), "X-axis should have log-scale formatting"
        assert any('10^' in label or '$10^' in label for label in y_labels), "Y-axis should have log-scale formatting"

    def test_mixed_scales(self):
        """Test mixing linear and log scales."""
        def func(n, T):
            return n * T

        # Linear x, log y
        fig1, ax1 = design_plot(
            function_list=[func],
            contours=[[10]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (0, 100),
                'T_range': (1, 100),
                'xscale': 'linear',
                'yscale': 'log',
                'show_plot': False,
            }
        )
        assert ax1.get_xscale() == 'linear'
        # Check that y-axis has log-scale formatting
        y_labels = [label.get_text() for label in ax1.get_yticklabels()]
        assert any('10^' in label or '$10^' in label for label in y_labels), "Y-axis should have log-scale formatting"

        # Log x, linear y
        fig2, ax2 = design_plot(
            function_list=[func],
            contours=[[10]],
            kwargs_parameters={},
            kwargs_plot={
                'n_range': (1, 100),
                'T_range': (0, 100),
                'xscale': 'log',
                'yscale': 'linear',
                'show_plot': False,
            }
        )
        # Check that x-axis has log-scale formatting
        x_labels = [label.get_text() for label in ax2.get_xticklabels()]
        assert any('10^' in label or '$10^' in label for label in x_labels), "X-axis should have log-scale formatting"
        assert ax2.get_yscale() == 'linear'
