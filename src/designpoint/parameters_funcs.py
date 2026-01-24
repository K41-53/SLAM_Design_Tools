import numpy as np

# examples of parameters and unit, n in 10^19, Te in eV
# kwargs = {
#     "B_max": 0.25, # T
#     "B_min": 0.05, # T
#     "a_s": 0.06, # m
#     "L": 1.5, # m
#     "R": 0.5, # m
#     "tau": 1, # Ti/Te
#     "tauE": 0.1, # ms
# }

def V_mirror(a_s, B_max, B_min, L, **kwargs):
    a_m = (a_s*np.sqrt(B_max/B_min))
    V = 2*L*a_m**2*np.pi
    return V

def V_stellarator(a_s, B_max, B_min, R, **kwargs):
    a_m = (a_s*np.sqrt(B_max/B_min))
    V = 2*np.pi*np.pi*a_s**2*R
    return V

def V_total(**kwargs):
    return V_mirror(**kwargs)+V_stellarator(**kwargs)

def volumn_ratio(**kwargs): # V_mirror/V_stellarator
    return V_mirror(**kwargs)/V_stellarator(**kwargs)

def sudo_power_ratio(**kwargs): #Psudo_mirror/ Psudo_stellarator
    return volumn_ratio(**kwargs) * kwargs["B_max"] / kwargs["B_min"]