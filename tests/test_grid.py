"""Tests for grid generation and function evaluation utilities."""

import pytest
import numpy as np
from designpoint.grid import create_grid, evaluate_function_on_grid


class TestCreateGrid:
    """Tests for create_grid function."""

    def test_basic_grid_creation(self):
        """Test basic grid generation with default points."""
        N, T = create_grid((0, 10), (0, 5), n_points=50)

        assert N.shape == (50, 50)
        assert T.shape == (50, 50)
        assert np.isclose(N.min(), 0.0)
        assert np.isclose(N.max(), 10.0)
        assert np.isclose(T.min(), 0.0)
        assert np.isclose(T.max(), 5.0)

    def test_grid_with_negative_ranges(self):
        """Test grid generation with negative values."""
        N, T = create_grid((-10, 10), (-5, 5), n_points=30)

        assert N.shape == (30, 30)
        assert T.shape == (30, 30)
        assert np.isclose(N.min(), -10.0)
        assert np.isclose(N.max(), 10.0)
        assert np.isclose(T.min(), -5.0)
        assert np.isclose(T.max(), 5.0)

    def test_grid_with_different_resolutions(self):
        """Test grid with different n_points values."""
        N1, T1 = create_grid((0, 10), (0, 10), n_points=10)
        N2, T2 = create_grid((0, 10), (0, 10), n_points=100)

        assert N1.shape == (10, 10)
        assert N2.shape == (100, 100)

    def test_grid_meshgrid_structure(self):
        """Test that grid has proper meshgrid structure."""
        N, T = create_grid((0, 10), (0, 5), n_points=10)

        # Each row of N should be identical
        for i in range(1, N.shape[0]):
            assert np.allclose(N[0, :], N[i, :])

        # Each column of T should be identical
        for j in range(1, T.shape[1]):
            assert np.allclose(T[:, 0], T[:, j])


class TestEvaluateFunctionOnGrid:
    """Tests for evaluate_function_on_grid function."""

    def test_vectorized_function(self):
        """Test evaluation of vectorized function."""
        def f(n, T, a=1):
            return n + T + a

        N, T = create_grid((0, 10), (0, 10), n_points=10)
        Z = evaluate_function_on_grid(f, N, T, {'a': 5})

        assert Z.shape == N.shape
        assert np.allclose(Z, N + T + 5)

    def test_scalar_function(self):
        """Test evaluation of scalar-only function (non-vectorized)."""
        def f_scalar(n, T, a=1):
            # Force scalar behavior by using Python conditionals
            if n > 5:
                return n + T + a
            else:
                return n - T + a

        N, T = create_grid((0, 10), (0, 10), n_points=10)
        Z = evaluate_function_on_grid(f_scalar, N, T, {'a': 5})

        assert Z.shape == N.shape
        # Verify a few points manually
        assert np.isclose(Z[0, 0], 0 - 0 + 5)  # n=0, T=0, n<=5
        assert np.isclose(Z[-1, -1], 10 + 10 + 5)  # n=10, T=10, n>5

    def test_with_kwargs_parameters(self):
        """Test that kwargs_parameters are passed correctly."""
        def f(n, T, alpha=1, beta=1):
            return alpha * n + beta * T

        N, T = create_grid((0, 10), (0, 10), n_points=10)
        Z = evaluate_function_on_grid(f, N, T, {'alpha': 2, 'beta': 3})

        assert np.allclose(Z, 2 * N + 3 * T)

    def test_complex_function(self):
        """Test evaluation of more complex function."""
        def f(n, T, k=1):
            return np.sin(n) * np.cos(T) + k

        N, T = create_grid((0, 2*np.pi), (0, 2*np.pi), n_points=20)
        Z = evaluate_function_on_grid(f, N, T, {'k': 0.5})

        assert Z.shape == N.shape
        assert np.allclose(Z, np.sin(N) * np.cos(T) + 0.5)

    def test_division_function(self):
        """Test function with division (density-like constraint)."""
        def density(n, T, min_density=10):
            return n / T - min_density

        N, T = create_grid((1, 100), (1, 10), n_points=20)
        Z = evaluate_function_on_grid(density, N, T, {'min_density': 10})

        assert Z.shape == N.shape
        assert np.allclose(Z, N / T - 10)

    def test_empty_kwargs(self):
        """Test evaluation with empty kwargs_parameters."""
        def f(n, T):
            return n * T

        N, T = create_grid((0, 10), (0, 10), n_points=10)
        Z = evaluate_function_on_grid(f, N, T, {})

        assert Z.shape == N.shape
        assert np.allclose(Z, N * T)

    def test_function_returning_wrong_shape_falls_back(self):
        """Test that functions returning wrong shape use element-wise fallback."""
        def f_bad_shape(n, T, a=1):
            # This will fail vectorization check
            if isinstance(n, np.ndarray):
                return n[0, 0] + T[0, 0] + a  # Wrong: returns scalar instead of array
            return n + T + a

        N, T = create_grid((0, 10), (0, 10), n_points=5)
        Z = evaluate_function_on_grid(f_bad_shape, N, T, {'a': 5})

        # Should still work via element-wise fallback
        assert Z.shape == N.shape
        # Verify a few points
        for i in range(Z.shape[0]):
            for j in range(Z.shape[1]):
                assert np.isclose(Z[i, j], N[i, j] + T[i, j] + 5)


class TestGridIntegration:
    """Integration tests for grid utilities."""

    def test_full_workflow(self):
        """Test complete workflow from grid creation to function evaluation."""
        # Define a constraint function
        def constraint(n, T, threshold=10):
            return n / T - threshold

        # Create grid (avoid T=0 to prevent division by zero)
        N, T = create_grid((0, 1000), (1, 100), n_points=50)

        # Evaluate function
        Z = evaluate_function_on_grid(constraint, N, T, {'threshold': 10})

        # Verify results
        assert Z.shape == (50, 50)
        assert np.allclose(Z, N / T - 10)

        # Check that contour level 0 represents the boundary
        # (where n/T = threshold)
        zero_contour = np.isclose(Z, 0, atol=1.0)
        assert zero_contour.any()  # Should have points near the boundary

    def test_multiple_functions_same_grid(self):
        """Test evaluating multiple functions on the same grid."""
        def f1(n, T, a=1):
            return n + T - a

        def f2(n, T, b=2):
            return n**2 + T**2 - b

        N, T = create_grid((0, 10), (0, 10), n_points=20)

        Z1 = evaluate_function_on_grid(f1, N, T, {'a': 5})
        Z2 = evaluate_function_on_grid(f2, N, T, {'b': 100})

        assert Z1.shape == N.shape
        assert Z2.shape == N.shape
        assert np.allclose(Z1, N + T - 5)
        assert np.allclose(Z2, N**2 + T**2 - 100)
