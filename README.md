# Design Point Search for SLAM

A Python package for visualizing design space constraints in SLAM (Simultaneous Localization and Mapping) systems through 2D contour plots.

## Features

- Plot multiple constraint functions on a single 2D grid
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
def density_constraint(n, T, min_density=10, **kwargs):
    """Points per unit time must exceed minimum density."""
    return n / T - min_density

# Create the plot
fig, ax = design_plot(
    function_list=[density_constraint],
    contours=[[0]],  # Zero contour = constraint boundary
    kwargs_parameters={'min_density': 10},
    kwargs_plot={
        'n_range': (0, 1000),
        'T_range': (0, 100),
        'xlabel': 'Number of points (n)',
        'ylabel': 'Time (T)',
        'title': 'SLAM Density Constraint'
    }
)
```

### Multiple Constraints

```python
# Define multiple constraint functions
def density_constraint(n, T, min_density=10, **kwargs):
    return n / T - min_density

def points_constraint(n, T, max_points=1000, **kwargs):
    return max_points - n

def time_constraint(n, T, max_time=100, **kwargs):
    return max_time - T

# Plot all constraints together
fig, ax = design_plot(
    function_list=[density_constraint, points_constraint, time_constraint],
    contours=[[0], [0], [0]],
    kwargs_parameters={
        'min_density': 10,
        'max_points': 1000,
        'max_time': 100
    },
    kwargs_plot={
        'n_range': (0, 1500),
        'T_range': (0, 150),
        'labels': ['Density ≥ 10', 'Points ≤ 1000', 'Time ≤ 100'],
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

Creates a 2D contour plot of multiple functions with different constraint levels.

**Parameters:**

- `function_list`: List of functions with signature `func(n, T, **kwargs) -> float`
  - Each function takes two variables (n, T) plus keyword parameters
  - Functions can accept scalar or numpy array inputs

- `contours`: List of contour levels for each function
  - Must have same length as `function_list`
  - Each element is a list of contour levels for that function
  - Example: `[[0], [10, 20], [0, 5, 10]]` for 3 functions

- `kwargs_parameters`: Dictionary of parameters passed to all functions
  - Shared across all functions in `function_list`
  - Example: `{'min_density': 10, 'max_points': 1000}`

- `kwargs_plot`: Dictionary of plotting configuration parameters
  - Grid parameters: `n_range`, `T_range`, `n_points`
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