
from pydantic import BaseModel
from typing import Optional, Dict

class SoilTestCreate(BaseModel):
    farmer_id: Optional[int] = None # Optional for guest users
    crop: str
    soil_type: str
    n: float
    p: float
    k: float
    ph: float
    ec: float
    oc: float
    # Micros
    s: Optional[float] = None
    zn: Optional[float] = None
    fe: Optional[float] = None
    cu: Optional[float] = None
    mn: Optional[float] = None
    b: Optional[float] = None

class FertilizerRecommendation(BaseModel):
    n_kg_ha: float
    p_kg_ha: float
    k_kg_ha: float
    bags: Dict[str, float]

class SoilTestResponse(BaseModel):
    id: Optional[int]
    recommendation: FertilizerRecommendation
    advice: Optional[str] = None
