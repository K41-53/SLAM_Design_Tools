import pytest
import numpy as np
from designpoint.targets import (
    rhoStar_ion_mirror,
    rhoStar_ion_st,
    beta_st,
    beta_m,
    nu_star_e,
    nu_star_i,
    power_heating,
    sudo_power
)

def test_rhoStar_ion_mirror():
    # Test normal operation
    result = rhoStar_ion_mirror(n=1.0, Te=1000, tau=1.0, a_s=0.06, B_max=0.25, B_min=0.05)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    result = rhoStar_ion_mirror(n=0.01, Te=1, tau=0.1, a_s=0.01, B_max=0.01, B_min=0.001)
    assert isinstance(result, float)
    assert result > 0

def test_rhoStar_ion_st():
    # Test normal operation
    result = rhoStar_ion_st(n=1.0, Te=1000, tau=1.0, a_s=0.06, B_max=0.25, B_min=0.05)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    result = rhoStar_ion_st(n=0.01, Te=1, tau=0.1, a_s=0.01, B_max=0.01, B_min=0.001)
    assert isinstance(result, float)
    assert result > 0

def test_beta_st():
    # Test normal operation
    result = beta_st(n=1.0, Te=1000, B_max=0.25, tau=1.0)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    result = beta_st(n=0.01, Te=1, B_max=0.01, tau=0.1)
    assert isinstance(result, float)
    assert result > 0

def test_beta_m():
    # Test normal operation
    result = beta_m(n=1.0, Te=1000, B_min=0.05, tau=1.0)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    result = beta_m(n=0.01, Te=1, B_min=0.001, tau=0.1)
    assert isinstance(result, float)
    assert result > 0

def test_nu_star_e():
    # Test normal operation
    result = nu_star_e(n=1.0, Te=1000, L=1.5)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    result = nu_star_e(n=0.01, Te=1, L=0.1)
    assert isinstance(result, float)
    assert result > 0

def test_nu_star_i():
    # Test normal operation
    result = nu_star_i(n=1.0, Te=1000, L=1.5, tau=1.0)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    result = nu_star_i(n=0.01, Te=1, L=0.1, tau=0.1)
    assert isinstance(result, float)
    assert result > 0

def test_power_heating():
    # Test normal operation
    result = power_heating(
        n=1.0, Te=1000, tau=1.0, tauE=0.1,
        a_s=0.06, R=0.5, L=1.5, B_max=0.25, B_min=0.05
    )
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    result = power_heating(
        n=0.01, Te=1, tau=0.1, tauE=0.01,
        a_s=0.01, R=0.1, L=0.1, B_max=0.01, B_min=0.001
    )
    assert isinstance(result, float)
    assert result > 0

def test_sudo_power():
    # Test normal operation
    kwargs = {
        "B_max": 0.25,
        "B_min": 0.05,
        "a_s": 0.06,
        "L": 1.5,
        "R": 0.5,
        "tau": 1,
        "tauE": 0.1
    }
    result = sudo_power(n=1.0, Te=1000, **kwargs)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    kwargs = {
        "B_max": 0.01,
        "B_min": 0.001,
        "a_s": 0.01,
        "L": 0.1,
        "R": 0.1,
        "tau": 0.1,
        "tauE": 0.01
    }
    result = sudo_power(n=0.01, Te=1, **kwargs)
    assert isinstance(result, float)
    assert result > 0

if __name__ == "__main__":
    pytest.main()