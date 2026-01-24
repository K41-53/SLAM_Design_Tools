import pytest
import numpy as np
from designpoint.parameters_funcs import (
    V_mirror,
    V_stellarator,
    V_total,
    volumn_ratio,
    sudo_power_ratio
)

def test_V_mirror():
    # Test normal operation
    result = V_mirror(a_s=0.06, B_max=0.25, B_min=0.05, L=1.5)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    result = V_mirror(a_s=0.01, B_max=0.01, B_min=0.001, L=0.1)
    assert isinstance(result, float)
    assert result > 0

def test_V_stellarator():
    # Test normal operation
    result = V_stellarator(a_s=0.06, B_max=0.25, B_min=0.05, R=0.5)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    result = V_stellarator(a_s=0.01, B_max=0.01, B_min=0.001, R=0.1)
    assert isinstance(result, float)
    assert result > 0

def test_V_total():
    # Test normal operation
    kwargs = {
        "B_max": 0.25,
        "B_min": 0.05,
        "a_s": 0.06,
        "L": 1.5,
        "R": 0.5
    }
    result = V_total(**kwargs)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    kwargs = {
        "B_max": 0.01,
        "B_min": 0.001,
        "a_s": 0.01,
        "L": 0.1,
        "R": 0.1
    }
    result = V_total(**kwargs)
    assert isinstance(result, float)
    assert result > 0

def test_volumn_ratio():
    # Test normal operation
    kwargs = {
        "B_max": 0.25,
        "B_min": 0.05,
        "a_s": 0.06,
        "L": 1.5,
        "R": 0.5
    }
    result = volumn_ratio(**kwargs)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    kwargs = {
        "B_max": 0.01,
        "B_min": 0.001,
        "a_s": 0.01,
        "L": 0.1,
        "R": 0.1
    }
    result = volumn_ratio(**kwargs)
    assert isinstance(result, float)
    assert result > 0

def test_sudo_power_ratio():
    # Test normal operation
    kwargs = {
        "B_max": 0.25,
        "B_min": 0.05,
        "a_s": 0.06,
        "L": 1.5,
        "R": 0.5
    }
    result = sudo_power_ratio(**kwargs)
    assert isinstance(result, float)
    assert result > 0

    # Test edge case with minimal values
    kwargs = {
        "B_max": 0.01,
        "B_min": 0.001,
        "a_s": 0.01,
        "L": 0.1,
        "R": 0.1
    }
    result = sudo_power_ratio(**kwargs)
    assert isinstance(result, float)
    assert result > 0

if __name__ == "__main__":
    pytest.main()