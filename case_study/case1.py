#%%
import numpy as np
from designpoint import design_plot
from scipy.constants import mu_0, m_e, m_p, elementary_charge

# %% n in 10^19, T in eV
kwargs = {
    "B_max": 0.3, # T
    "B_min": 0.1, # T
    "a_s": 0.06, # m
    "L": 1.5,# m
    "R": 0.5,
}

def rhoStar_ion_mirror(n, T, a_s, B_max, B_min, **kwargs):
    rho = np.sqrt(m_p*T*elementary_charge)/(elementary_charge*B_min)
    rhoStar = rho / (a_s*np.sqrt(B_max/B_min))
    return rhoStar
#%%

fig2, ax2 = design_plot(
        function_list=[
            rhoStar_ion_mirror
        ],
        contours=[
            [0.05, 0.1],      # Beta limit boundary
        ],
        kwargs_parameters=kwargs,
        kwargs_plot={
            'n_range': (0, 10),
            'T_range': (0, 150),
            'title': 'SLAM Design Space - Multiple Constraints',
            'labels': [
                r'$\rho^*_m$',
            ],
            'colors': ['C0'],
            'linestyles': ['dashed'],
            'linewidths': [2.0],
            'show_legend': False,
            'show_plot': True,
            'add_labels': True,  # Enable contour labels
            'label_fontsize': 15,
        }
    )
# %%
