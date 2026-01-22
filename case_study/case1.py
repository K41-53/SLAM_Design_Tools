#%%
import numpy as np
from designpoint import design_plot
from scipy.constants import mu_0, m_e, m_p, elementary_charge

# %% n in 10^19, T in eV
kwargs = {
    "B_max": 0.2, # T
    "B_min": 0.1, # T
    "a_s": 0.06, # m
    "L": 1.5,# m
    "R": 0.5,
}

def rhoStar_ion_mirror(n, T, a_s, B_max, B_min, **kwargs):
    rho = np.sqrt(m_p*T*elementary_charge)/(elementary_charge*B_min)
    rhoStar = rho / (a_s*np.sqrt(B_max/B_min))
    return rhoStar

def rhoStar_ion_st(n, T, a_s, B_max, B_min, **kwargs):
    rho = np.sqrt(m_p*T*elementary_charge)/(elementary_charge*B_max)
    rhoStar = rho / a_s
    return rhoStar

def beta_st(n, T, B_max, **kwargs):
    return n*10**19*T*elementary_charge*2*mu_0/B_max**2

def beta_m(n, T, B_min, **kwargs):
    return n*10**19*T*elementary_charge*2*mu_0/B_min**2

def nu_star_e(n, T):
    pass

def nu_star_i(n, T):
    pass
#%%

fig1, ax1 = design_plot(
        function_list=[
            rhoStar_ion_mirror,
            rhoStar_ion_st,
            beta_st,
            beta_m,
        ],
        contours=[
            [0.01, 0.05, 0.1, 0.2, 0.3], # rho mirror
            [0.01, 0.05, 0.1, 0.2 ,0.3], # rho stellarator
            [0.01, 0.05], # st beta
            [0.1, 0.3, 0.5] # mirror beta
        ],
        kwargs_parameters=kwargs,
        kwargs_plot={
            'n_range': (0, 10),
            'T_range': (0, 150),
            'title': f'{kwargs}',
            'labels': [
                r'$\rho^*_m$',
                r'$\rho^*_s$',
                r'$\beta_{s}$',
                r'$\beta_{m}$',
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
