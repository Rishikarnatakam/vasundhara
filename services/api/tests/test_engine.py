
import pytest
from services.api.engine import calculate_stcr, get_fertilizer_bags

def test_calculate_stcr_tnau_rice():
    """
    Test STCR calculation with TNAU coefficients for Rice (Red sandy loam - Irugur).
    Ref: F = Slope * T - Intercept * STV
    
    N: 5.19 T - 0.89 SN
    P: 2.27 T - 4.50 SP
    K: 3.11 T - 0.59 SK
    """
    
    slope = {"N": 5.19, "P": 2.27, "K": 3.11}
    intercept = {"N": 0.89, "P": 4.50, "K": 0.59}
    
    target_yield = 70.0 # q/ha (7 t/ha)
    stv_n = 200.0
    stv_p = 20.0
    stv_k = 150.0
    
    result = calculate_stcr(target_yield, stv_n, stv_p, stv_k, slope, intercept)
    
    # N = 5.19 * 70 - 0.89 * 200 = 363.3 - 178.0 = 185.3
    # Allow small float error
    assert abs(result["N"] - 185.3) < 0.2
    
    # P = 2.27 * 70 - 4.50 * 20 = 158.9 - 90.0 = 68.9
    assert abs(result["P"] - 68.9) < 0.2
    
    # K = 3.11 * 70 - 0.59 * 150 = 217.7 - 88.5 = 129.2
    assert abs(result["K"] - 129.2) < 0.2

def test_calculate_stcr_zero_dose():
    slope = {"N": 2.0, "P": 1.0, "K": 1.5}
    intercept = {"N": 1.0, "P": 2.0, "K": 0.5}
    
    target_yield = 10 
    stv_n = 500 # High soil N
    
    # N = 2*10 - 1*500 = 20 - 500 = Negative
    
    result = calculate_stcr(target_yield, stv_n, 10, 10, slope, intercept)
    
    assert result["N"] == 0.0

def test_bag_converter():
    bags = get_fertilizer_bags(46, 16, 60)
    assert abs(bags["Urea"] - 100.0) < 0.1
    assert abs(bags["SSP"] - 100.0) < 0.1
    assert abs(bags["MOP"] - 100.0) < 0.1
