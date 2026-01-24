import numpy as np
from scipy.constants import mu_0, m_e, m_p, elementary_charge
from designpoint.parameters_funcs import V_mirror, V_stellarator

# examples of parameters and unit, 
# n in 10^{19} m^{-3}, Te in eV
# kwargs = {
#     "B_max": 0.25, # T
#     "B_min": 0.05, # T
#     "a_s": 0.06, # m
#     "L": 1.5, # m
#     "R": 0.5, # m
#     "tau": 1, # Ti/Te
#     "tauE": 0.1, # ms
# }

def rhoStar_ion_mirror(n, Te, tau, a_s, B_max, B_min, **kwargs):
    """
    Calculate normalized ion Larmor radius for mirror configuration.
    
    Parameters:
    -----------
    n : float
        Density in 10^19 m^-3
    Te : float
        Electron temperature in eV
    tau : float
        Ratio of ion to electron temperature (Ti/Te)
    a_s : float
        Minor radius in m
    B_max : float
        Maximum magnetic field in T
    B_min : float
        Minimum magnetic field in T
    
    Returns:
    --------
    float
        Normalized ion Larmor radius (dimensionless)
    """
    rho = np.sqrt(m_p*Te*tau*elementary_charge)/(elementary_charge*B_min)
    rhoStar = rho / (a_s*np.sqrt(B_max/B_min))
    return rhoStar

def rhoStar_ion_st(n, Te, tau, a_s, B_max, B_min, **kwargs):
    """
    Calculate normalized ion Larmor radius for stellarator configuration.
    
    Parameters:
    -----------
    n : float
        Density in 10^19 m^-3
    Te : float
        Electron temperature in eV
    tau : float
        Ratio of ion to electron temperature (Ti/Te)
    a_s : float
        Stellarator minor radius in m
    B_max : float
        Maximum magnetic field in T
    B_min : float
        Minimum magnetic field in T
    
    Returns:
    --------
    float
        Normalized ion Larmor radius (dimensionless)
    """
    rho = np.sqrt(m_p*Te*tau*elementary_charge)/(elementary_charge*B_max)
    rhoStar = rho / a_s
    return rhoStar

def beta_st(n, Te, B_max, tau, **kwargs):
    """
    Calculate plasma beta for stellarator configuration.
    
    Parameters:
    -----------
    n : float
        Density in 10^19 m^-3
    Te : float
        Electron temperature in eV
    B_max : float
        Maximum magnetic field in T
    tau : float
        Ratio of ion to electron temperature (Ti/Te)
    
    Returns:
    --------
    float
        Plasma beta (dimensionless)
    """
    return n*10**19*Te*(1+tau)*elementary_charge*2*mu_0/B_max**2

def beta_m(n, Te, B_min, tau, **kwargs):
    """
    Calculate plasma beta for mirror configuration.
    
    Parameters:
    -----------
    n : float
        Density in 10^19 m^-3
    Te : float
        Electron temperature in eV
    B_min : float
        Minimum magnetic field in T
    tau : float
        Ratio of ion to electron temperature (Ti/Te)
    
    Returns:
    --------
    float
        Plasma beta (dimensionless)
    """
    return n*10**19*Te*(1+tau)*elementary_charge*2*mu_0/B_min**2

def nu_star_e(n, Te, L, **kwargs):
    """
    Calculate electron collisionality parameter nu_star_e.
    
    nu_star = nu_e * tau_transit_e
    
    Parameters:
    -----------
    n : float or array
        Density in 10^19 m^-3
    T : float or array
        Temperature in eV
    L : float
        Mirror length in m
    
    Returns:
    --------
    nu_star_e : float or array
        Electron collisionality parameter (dimensionless)
    """
    # Convert density to cm^-3
    n_cm = n * 1e13  # from 10^19 m^-3 to cm^-3
    
    # Coulomb logarithm (typical value for fusion plasmas)
    lnLambda = 17.0
    
    # Electron-ion collision frequency (s^-1)
    # Formula: nu_e = 2.91e-6 * n_e * lnLambda / T_e^(3/2)
    nu_e = 2.91e-6 * n_cm * lnLambda / (Te**(3/2))
    
    # Electron thermal velocity: v_th_e = sqrt(T*e/m_e)
    v_th_e = np.sqrt(Te * elementary_charge / m_e)
    
    # Electron transit time
    tau_e = L / v_th_e
    
    # Electron collisionality parameter
    nu_star_e = nu_e * tau_e
    
    return nu_star_e

def nu_star_i(n, Te, L, tau, **kwargs):
    """
    Calculate ion collisionality parameter nu_star_i.
    
    nu_star = nu_i * tau_transit_i
    
    Parameters:
    -----------
    n : float or array
        Density in 10^19 m^-3
    T : float or array
        Temperature in eV (assuming T_i = T_e)
    L : float
        Mirror length in m
    
    Returns:
    --------
    nu_star_i : float or array
        Ion collisionality parameter (dimensionless)
    """
    # Convert density to cm^-3
    T = Te*tau
    n_cm = n * 1e13  # from 10^19 m^-3 to cm^-3
    
    # Coulomb logarithm (typical value for fusion plasmas)
    lnLambda = 17.0
    
    # Ion-ion collision frequency (s^-1)
    # Formula: nu_i = 4.80e-8 * n_i * lnLambda / T_i^(3/2)
    nu_i = 4.80e-8 * n_cm * lnLambda / (T**(3/2))
    
    # Ion thermal velocity: v_th_i = sqrt(T*e/m_p)
    v_th_i = np.sqrt(T * elementary_charge / m_p)
    
    # Ion transit time
    tau_i = L / v_th_i
    
    # Ion collisionality parameter
    nu_star_i = nu_i * tau_i
    
    return nu_star_i

def power_heating(n, Te, tau, tauE, a_s, R, L, B_max, B_min, **kwargs):
    """
    Calculate required heating power for plasma confinement.
    
    Parameters:
    -----------
    n : float
        Density in 10^19 m^-3
    Te : float
        Electron temperature in eV
    tau : float
        Ratio of ion to electron temperature (Ti/Te)
    tauE : float
        Energy confinement time in ms
    a_s : float
        Minor radius in m
    R : float
        Major radius in m
    L : float
        Mirror length in m
    B_max : float
        Maximum magnetic field in T
    B_min : float
        Minimum magnetic field in T
    
    Returns:
    --------
    float
        Required heating power in kW
    """
    a_m = (a_s*np.sqrt(B_max/B_min))
    V = 2*L*a_m**2*np.pi + 2*np.pi*np.pi*a_s**2*R
    return V*n*Te*(1+tau)*elementary_charge*10**19/tauE # kW

def sudo_power(n, Te, **kwargs):
    """
    Calculate approximate power requirements for plasma confinement.
    
    Parameters:
    -----------
    n : float
        Density in 10^19 m^-3
    Te : float
        Electron temperature in eV
    B_min: float
        B in mirror in T
    B_max: float
        B in stellarator in T
    
    Returns:
    --------
    float
        Approximate power requirement in kW
    """
    # n = 0.25 sqrt(PB/a^2R)
    power_s = (0.1*n / (0.25*np.pi*np.sqrt(2)))**2 * V_stellarator(**kwargs) / kwargs["B_max"]
    power_m = (0.1*n / (0.25*np.pi*np.sqrt(2)))**2 * V_mirror(**kwargs) / kwargs["B_min"]
    power = power_m + power_s # MW
    return power * 1000 # kW
