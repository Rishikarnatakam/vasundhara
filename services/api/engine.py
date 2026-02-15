
from typing import Dict, Optional

def calculate_stcr(
    target_yield: float, # q/ha or t/ha
    stv_n: float, 
    stv_p: float, 
    stv_k: float,
    slope: Dict[str, float], # Slope coefficient (e.g. 5.19 for N)
    intercept: Dict[str, float], # Intercept coefficient (e.g. 0.89 for N)
    # Organic manure inputs would go here (on_n, etc.) - ignored for manual entry MVP
) -> Dict[str, float]:
    """
    Calculate fertilizer dose using Linear STCR equation:
    F = Slope * T - Intercept * STV
    """
    
    def calc_nutrient(nutrient: str, stv: float) -> float:
        s = slope.get(nutrient, 0)
        i = intercept.get(nutrient, 0)
        
        # Formula: F = (Slope * T) - (Intercept * STV)
        # Note: If intercept is negative in DB, it becomes addition?
        # Usually formula is written as "Minus Intercept * STV".
        # Let's assume positive intercept means subtraction.
        
        dose = (s * target_yield) - (i * stv)
        
        if dose < 0:
            return 0.0
            
        return round(dose, 2)

    return {
        "N": calc_nutrient("N", stv_n),
        "P": calc_nutrient("P", stv_p),
        "K": calc_nutrient("K", stv_k)
    }

def get_fertilizer_bags(n_req: float, p_req: float, k_req: float) -> Dict[str, float]:
    """
    Convert NPK kg/ha to standard bags.
    """
    # Urea: 46% N -> 1 kg N = 2.17 kg Urea
    urea_kg = n_req / 0.46
    
    # SSP: 16% P -> 1 kg P = 6.25 kg SSP
    ssp_kg = p_req / 0.16
    
    # MOP: 60% K -> 1 kg K = 1.67 kg MOP
    mop_kg = k_req / 0.60
    
    return {
        "Urea": round(urea_kg, 1),
        "SSP": round(ssp_kg, 1),
        "MOP": round(mop_kg, 1)
    }
