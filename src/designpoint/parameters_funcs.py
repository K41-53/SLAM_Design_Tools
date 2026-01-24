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
    """
    Calculate volume of mirror configuration.
    
    Parameters:
    -----------
    a_s : float
        Stellarator minor radius in m
    B_max : float
        Maximum magnetic field in T
    B_min : float
        Minimum magnetic field in T
    L : float
        Mirror length in m
    
    Returns:
    --------
    float
        Volume in m^3
    """
    a_m = (a_s*np.sqrt(B_max/B_min))
    V = 2*L*a_m**2*np.pi
    return V

def V_stellarator(a_s, B_max, B_min, R, **kwargs):
    """
    Calculate volume of stellarator configuration.
    
    Parameters:
    -----------
    a_s : float
        Stellarator minor radius in m
    B_max : float
        Maximum magnetic field in T
    B_min : float
        Minimum magnetic field in T
    R : float
        Major radius in m
    
    Returns:
    --------
    float
        Volume in m^3
    """
    a_m = (a_s*np.sqrt(B_max/B_min))
    V = 2*np.pi*np.pi*a_s**2*R
    return V

def V_total(**kwargs):
    """
    Calculate total volume of combined mirror and stellarator configuration.
    
    Returns:
    --------
    float
        Total volume in m^3
    """
    return V_mirror(**kwargs)+V_stellarator(**kwargs)

def volumn_ratio(**kwargs): # V_mirror/V_stellarator
    """
    Calculate volume ratio between mirror and stellarator configurations.
    
    Returns:
    --------
    float
        Volume ratio (dimensionless)
    """
    return V_mirror(**kwargs)/V_stellarator(**kwargs)

def sudo_power_ratio(**kwargs): #Psudo_mirror/ Psudo_stellarator
    """
    Calculate approximate power ratio between mirror and stellarator configurations.
    
    Returns:
    --------
    float
        Power ratio (dimensionless)
    """
    return volumn_ratio(**kwargs) * kwargs["B_max"] / kwargs["B_min"]
