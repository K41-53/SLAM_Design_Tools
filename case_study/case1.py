# %%
import numpy as np
from designpoint import design_plot
from designpoint.targets import (
    rhoStar_ion_mirror,
    rhoStar_ion_st,
    beta_m,
    beta_st,
    nu_star_e,
    nu_star_i,
    power_heating,
    sudo_power,
)
from designpoint.parameters_funcs import (
    V_stellarator,
    V_mirror,
    V_total,
    volumn_ratio,
    sudo_power_ratio,
)

# %% n in 10^19, T in eV
parameters = {
    "B_max": [0.25, "T"],
    "B_min": [0.05, "T"],
    "a_s": [0.06, "m"],
    "L": [1.5, "m"],
    "R": [0.5, "m"],
    "tau": [0.1, ""],  # Ti/Te
    "tauE": [1, "ms"],
}
param_funcs = [
    [V_stellarator, r"$m^3$"],
    [V_mirror, r"$m^3$"],
    [V_total, r"$m^3$"],
    [volumn_ratio, r""],
    [sudo_power_ratio, r""],
]
target_funcs_info = [
    [rhoStar_ion_st, r"$\rho^*_s$"],
    [rhoStar_ion_mirror, r"$\rho^*_m$"],
    [beta_st, r"$\beta_{s}$"],
    [beta_m, r"$\beta_{m}$"],
    [nu_star_e, r"$\nu^*_e$"],
    [nu_star_i, r"$\nu^*_i$"],
    [power_heating, r"$P(kW)$"],
    [sudo_power, r"$P_{sudo}(kW)$"],
]
contours = [
    [0.01, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3],  # rho stellarator
    [0.01, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3],  # rho mirror
    [0.01, 0.05, 0.1],  # st beta
    [0.01, 0.1, 0.3, 0.5, 0.7],  # mirror beta
    [0.1, 1, 10],  # nu_star_e
    [0.1, 1, 10],  # nu_star_i
    [1, 10, 100, 1000, 2000],  # heating power in kW
    [1, 10, 100, 1000, 2000],  # sudo heating power in kW
]
# %% parsing information for kwargs and title

kwargs = {k: v[0] for k, v in parameters.items()}
# First line: parameters with units
param_line = ", ".join(
    f"{k}={val}{unit}" if unit else f"{k}={val}"
    for k, (val, unit) in parameters.items()
)
# Second line: function values
func_line = ", ".join(
    f"{fn.__name__}={fn(**kwargs):.2f} {unit}" for fn, unit in param_funcs
)
title = f"{param_line}\n{func_line}"

# %% plot
fig1, ax1 = design_plot(
    function_list=[info[0] for info in target_funcs_info],
    contours=contours,
    kwargs_parameters=kwargs,
    kwargs_plot={
        "n_range": (1e-3, 10),
        "T_range": (0.1, 150),
        "title": title,
        "labels": [info[1] for info in target_funcs_info],
        "colors": ["C0", "C0", "C1", "C1", "C2", "C2", "C3", "C4"],
        "linestyles": ["dashed", "dotted"] * 2 + ["dashed"] * 4,
        "linewidths": [2.0] * 8,
        "show_legend": False,
        "show_plot": True,
        "add_labels": True,  # Enable contour labels
        "label_fontsize": 15,
        "xscale": "log",
        # 'yscale': 'log',
        "n_points": 101,
    },
)
fig1.savefig("case1")
# %%
