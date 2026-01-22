# Design Point Search for SLAM

A Python package for visualizing design space constraints in SLAM (Simultaneous Localization and Mapping) systems through 2D contour plots. The package plots density (n) versus electron temperature (T) to help explore feasible operating regions.

## Features

- Plot multiple constraint functions on a single 2D grid (density vs electron temperature)
- Flexible contour levels for each function
- Comprehensive customization options (colors, line styles, labels)
- Support for both vectorized and scalar functions
- Easy-to-use API with sensible defaults

## Installation

### From source (development)

```bash
# Clone the repository
cd DesignPoint

# Install in development mode
pip install -e .

# Or install with development dependencies
pip install -e ".[dev]"
```

## Usage

### Basic Example

```python
from designpoint import design_plot

# Define a constraint function
def beta_limit(n, T, beta_N=0.03, **kwargs):
    """Normalized beta constraint: β_N = n/T^2."""
    return n / T**2 - beta_N

# Create the plot
fig, ax = design_plot(
    function_list=[beta_limit],
    contours=[[0]],  # Zero contour = constraint boundary
    kwargs_parameters={'beta_N': 0.03},
    kwargs_plot={
        'n_range': (1e19, 1e21),
        'T_range': (1, 100),
        'title': 'SLAM Beta Constraint'
    }
)
```

### Multiple Constraints

```python
# Define multiple constraint functions
def beta_limit(n, T, beta_N=0.03, **kwargs):
    """Beta limit: β_N = n/T^2."""
    return n / T**2 - beta_N

def density_limit(n, T, n_max=1e21, **kwargs):
    """Maximum density constraint."""
    return n_max - n

def temperature_limit(n, T, T_min=5, **kwargs):
    """Minimum temperature constraint."""
    return T - T_min

# Plot all constraints together
fig, ax = design_plot(
    function_list=[beta_limit, density_limit, temperature_limit],
    contours=[[0], [0], [0]],
    kwargs_parameters={
        'beta_N': 0.03,
        'n_max': 1e21,
        'T_min': 5
    },
    kwargs_plot={
        'n_range': (1e19, 2e21),
        'T_range': (1, 100),
        'labels': ['Beta limit', 'Density limit', 'Temperature limit'],
        'colors': ['blue', 'red', 'green'],
        'show_legend': True
    }
)
```

### More Examples

See `examples/basic_usage.py` for more comprehensive examples including:
- Multiple contour levels per function
- Custom styling options
- Saving plots to files

## API Reference

### Main Function

```python
def design_plot(
    function_list: List[Callable],
    contours: List[List[float]],
    kwargs_parameters: dict,
    kwargs_plot: dict
) -> Tuple[Figure, Axes]
```

Creates a 2D contour plot of multiple functions with different constraint levels. The plot shows density (n) on the x-axis and electron temperature (T) on the y-axis.

**Parameters:**

- `function_list`: List of functions with signature `func(n, T, **kwargs) -> float`
  - Each function takes two variables: n (density) and T (electron temperature)
  - Plus keyword parameters specified in `kwargs_parameters`
  - Functions can accept scalar or numpy array inputs

- `contours`: List of contour levels for each function
  - Must have same length as `function_list`
  - Each element is a list of contour levels for that function
  - Example: `[[0], [10, 20], [0, 5, 10]]` for 3 functions

- `kwargs_parameters`: Dictionary of parameters passed to all functions
  - Shared across all functions in `function_list`
  - Example: `{'beta_N': 0.03, 'n_max': 1e21}`

- `kwargs_plot`: Dictionary of plotting configuration parameters
  - Grid parameters: `n_range` (density range), `T_range` (temperature range), `n_points`
  - Figure parameters: `figsize`, `dpi`
  - Axes parameters: `xlabel`, `ylabel`, `title`, `grid`
  - Styling: `colors`, `linestyles`, `linewidths`, `labels`
  - Legend: `show_legend`, `legend_loc`
  - Output: `show_plot`, `save_path`

**Returns:**

- `fig`: Matplotlib Figure object for further customization
- `ax`: Matplotlib Axes object for further customization

## Running Tests

```bash
# Install with development dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/

# Run tests with coverage
pytest --cov=designpoint tests/
```

## Project Structure

```
DesignPoint/
├── src/designpoint/        # Main package
│   ├── __init__.py         # Public API
│   ├── plotting.py         # Main plotting function
│   ├── grid.py             # Grid generation utilities
│   └── validators.py       # Input validation
├── tests/                  # Test suite
│   ├── test_plotting.py    # Tests for plotting
│   └── test_grid.py        # Tests for grid utilities
├── examples/               # Usage examples
│   └── basic_usage.py      # Comprehensive examples
├── pyproject.toml          # Package configuration
└── README.md               # This file
```

## Requirements

- Python ≥ 3.9
- numpy ≥ 1.24.0
- matplotlib ≥ 3.7.0

## License

See LICENSE file for details.

## Author

Xu Chu (xc2135@princeton.edu)