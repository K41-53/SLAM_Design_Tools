#%%
import numpy as np
from designpoint import design_plot
from scipy.constants import mu_0, m_e, m_p, elementary_charge
from designpoint.targets import rhoStar_ion_mirror, rhoStar_ion_st, beta_m, beta_st, nu_star_e, nu_star_i, power_heating
from designpoint.parameters_funcs import V_stellarator, V_mirror, V_total, volumn_ratio

# %% n in 10^19, T in eV
# %% n in 10^19, T in eV
parameters = {
    "B_max": [0.25, 'T'],
    "B_min": [0.05, 'T'],
    "a_s": [0.06, 'm'],
    "L": [1.5, 'm'],
    "R": [0.5, 'm'],
    "tau": [.1, ''], # Ti/Te
    "tauE": [2, 'ms']
}
param_funcs = [
    [V_stellarator, r"$m^3$"], 
    [V_mirror, r'$m^3$'], 
    [V_total, r'$m^3$'], 
    [volumn_ratio, r''],
]
#%% parsing information

kwargs = {k: v[0] for k, v in parameters.items()}
# First line: parameters with units
param_line = ', '.join(
    f"{k}={val}{unit}" if unit else f"{k}={val}"
    for k, (val, unit) in parameters.items()
)
# Second line: function values
func_line = ', '.join(f"{fn.__name__}={fn(**kwargs):.2f} {unit}" for fn, unit in param_funcs)
title = f"{param_line}\n{func_line}"

#%%
fig1, ax1 = design_plot(
        function_list=[
            rhoStar_ion_st,
            rhoStar_ion_mirror,
            beta_st,
            beta_m,
            nu_star_e,
            nu_star_i,
            power_heating,
        ],
        contours=[
            [0.01, 0.1, 0.3], # rho stellarator
            [0.01, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3], # rho mirror
            [0.01, 0.05, 0.1], # st beta
            [0.1, 0.3, 0.5, 0.7], # mirror beta
            [0.1,1,10], # nu_star_e
            [0.1,1,10], # nu_star_i
            [20,30,50,100, 1000], # heating power in kW
        ],
        kwargs_parameters=kwargs,
        kwargs_plot={
            'n_range': (1e-3, 10),
            'T_range': (1, 150),
            'title': title,
            'labels': [
                r'$\rho^*_s$',
                r'$\rho^*_m$',
                r'$\beta_{s}$',
                r'$\beta_{m}$',
                r'$\nu^*_e$',
                r'$\nu^*_i$',
                r'$P(kW)$',
            ],
            'colors': ['C0', 'C0', "C1", "C1", "C2", "C2", "C3"],
            'linestyles': ['dashed', "dotted"]*2+['dashed']*3,
            'linewidths': [2.0],
            'show_legend': False,
            'show_plot': True,
            'add_labels': True,  # Enable contour labels
            'label_fontsize': 15,
            # 'xscale': 'log',
            # 'yscale': 'log',
        }
    )
fig1.savefig("case3")
# %%
