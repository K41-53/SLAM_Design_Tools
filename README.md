# Design Point Search for SLAM

A Python package for visualizing design space constraints in SLAM (Stellarator Linked Axisymmetric Mirror) through 2D contour plots. The package plots density (n) versus electron temperature (T) to help explore feasible operating regions.

## Features

- Plot multiple constraint functions on a single 2D grid (density vs electron temperature)
- **Logarithmic scale support** for x and y axes with automatic log-spaced grid generation
- Flexible contour levels for each function
- Comprehensive customization options (colors, line styles, labels)
- Support for both vectorized and scalar functions
- Easy-to-use API with sensible defaults

## Installation

### From source (development)

```bash
# Clone the repository, then
cd <project_root>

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

### Logarithmic Scale Plotting

For parameters spanning multiple orders of magnitude, use logarithmic scales:

```python
def power_law(n, T, alpha=10, **kwargs):
    """Power law constraint: n * T^2 = alpha."""
    return n * T**2 - alpha

# Plot with log-log scale
fig, ax = design_plot(
    function_list=[power_law],
    contours=[[1, 5, 10, 20, 50]],
    kwargs_parameters={'alpha': 10},
    kwargs_plot={
        'n_range': (1, 1000),      # Must be positive for log scale
        'T_range': (0.1, 100),     # Must be positive for log scale
        'xscale': 'log',           # Logarithmic x-axis
        'yscale': 'log',           # Logarithmic y-axis
        'grid': True,              # Grid automatically uses log spacing
        'title': 'Power Law Constraint (Log-Log Scale)',
        'xlabel': 'Density n (log scale)',
        'ylabel': 'Temperature T (log scale)',
    }
)
```

**Scale Options:**
- `'linear'` (default): Standard linear scale
- `'log'`: Logarithmic scale with automatic log-spaced grid generation

**Common Configurations:**
- **Log-Log**: `xscale='log', yscale='log'` - Both axes logarithmic
- **Semi-Log X**: `xscale='log', yscale='linear'` - Only x-axis logarithmic
- **Semi-Log Y**: `xscale='linear', yscale='log'` - Only y-axis logarithmic

**Requirements for Log Scale:**
- Ranges must have positive values (min > 0)
- Grid points automatically generated with `np.logspace()` instead of `np.linspace()`
- Matplotlib automatically handles logarithmic grid lines (major and minor)

**Benefits:**
- Visualize wide parameter ranges (multiple orders of magnitude)
- Power law relationships appear as straight lines in log-log plots
- Better resolution across wide ranges
- Ideal for SLAM fusion parameters (density, temperature, power)

### More Examples

See the examples directory for comprehensive demonstrations:
- `examples/basic_usage.py` - Multiple contour levels, custom styling, saving plots
- `examples/log_scale_example.py` - Logarithmic scale examples with SLAM physics constraints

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
  - Axes parameters: `xlabel`, `ylabel`, `title`, `grid`, `xscale` ('linear' or 'log'), `yscale` ('linear' or 'log')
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

## Function Summary

| Function Name | Description | Parameters | Return Value |
|---------------|-------------|------------|--------------|
| rhoStar_ion_mirror | Calculate normalized ion Larmor radius for mirror configuration | n (10^19 m^-3), Te (eV), tau (Ti/Te), a_s (m), B_max (T), B_min (T) | Normalized ion Larmor radius (dimensionless) |
| rhoStar_ion_st | Calculate normalized ion Larmor radius for stellarator configuration | n (10^19 m^-3), Te (eV), tau (Ti/Te), a_s (m), B_max (T), B_min (T) | Normalized ion Larmor radius (dimensionless) |
| beta_st | Calculate plasma beta for stellarator configuration | n (10^19 m^-3), Te (eV), B_max (T), tau (Ti/Te) | Plasma beta (dimensionless) |
| beta_m | Calculate plasma beta for mirror configuration | n (10^19 m^-3), Te (eV), B_min (T), tau (Ti/Te) | Plasma beta (dimensionless) |
| nu_star_e | Calculate electron collisionality parameter | n (10^19 m^-3), Te (eV), L (m) | Electron collisionality parameter (dimensionless) |
| nu_star_i | Calculate ion collisionality parameter | n (10^19 m^-3), Te (eV), L (m), tau (Ti/Te) | Ion collisionality parameter (dimensionless) |
| power_heating | Calculate required heating power for plasma confinement | n (10^19 m^-3), Te (eV), tau (Ti/Te), tauE (ms), a_s (m), R (m), L (m), B_max (T), B_min (T) | Required heating power (kW) |
| sudo_power | Calculate approximate power requirements for plasma confinement | n (10^19 m^-3), Te (eV), B_max(T), B_min(T) | Approximate power requirement (kW) |
| V_mirror | Calculate volume of mirror configuration | a_s (m), B_max (T), B_min (T), L (m) | Volume (m^3) |
| V_stellarator | Calculate volume of stellarator configuration | a_s (m), B_max (T), B_min (T), R (m) | Volume (m^3) |
| V_total | Calculate total volume of combined mirror and stellarator configuration | - | Total volume (m^3) |
| volumn_ratio | Calculate volume ratio between mirror and stellarator configurations | - | Volume ratio (dimensionless) |
| sudo_power_ratio | Calculate approximate power ratio between mirror and stellarator configurations | - | Power ratio (dimensionless) |

## Project Structure

```
DesignPoint/
├── src/designpoint/        # Main package
│   ├── __init__.py         # Public API
│   ├── plotting.py         # Main plotting function
│   ├── grid.py             # Grid generation utilities
│   └── validators.py       # Input validation
├── tests/                  # Test suite (56 tests)
│   ├── test_plotting.py    # Tests for plotting
│   ├── test_grid.py        # Tests for grid utilities
│   └── test_log_scale.py   # Tests for log scale features
├── examples/               # Usage examples
│   ├── basic_usage.py      # Comprehensive examples
│   └── log_scale_example.py # Log scale demonstrations
├── pyproject.toml          # Package configuration
└── README.md               # This file
```

## Requirements

- Python ≥ 3.9
- numpy ≥ 1.24.0
- matplotlib ≥ 3.7.0
- scipy

## License

See LICENSE file for details.

## Author

Xu Chu (xc2135@princeton.edu)