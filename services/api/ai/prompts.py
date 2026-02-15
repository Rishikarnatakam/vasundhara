
from services.api import schemas

def generate_fertilizer_prompt(
    data: schemas.SoilTestCreate,
    recommendation: schemas.FertilizerRecommendation
) -> str:
    """
    Constructs a detailed prompt for the AI agronomist.
    """
    
    # Format the input data
    input_section = f"""
    **Farm & Soil Details:**
    - Crop: {data.crop}
    - Soil Type: {data.soil_type}
    - pH: {data.ph} (Status: {"Acidic" if data.ph < 6 else "Alkaline" if data.ph > 7.5 else "Neutral"})
    - EC: {data.ec} dS/m
    - Organic Carbon: {data.oc}%
    
    **Soil Test Values (Nutrients Available):**
    - Nitrogen (N): {data.n} kg/ha
    - Phosphorus (P): {data.p} kg/ha
    - Potassium (K): {data.k} kg/ha
    
    **Micronutrients (if available):**
    - Sulphur: {data.s if data.s else "N/A"}
    - Zinc: {data.zn if data.zn else "N/A"}
    - Iron: {data.fe if data.fe else "N/A"}
    - Boron: {data.b if data.b else "N/A"}
    """

    # Format the STCR Calculated Values
    calc_section = f"""
    **STCR Calculated Requirement (Target Yield Basis):**
    - Nitrogen (N): {recommendation.n_kg_ha} kg/ha
    - Phosphorus (P): {recommendation.p_kg_ha} kg/ha
    - Potassium (K): {recommendation.k_kg_ha} kg/ha
    
    **Suggested Fertilizer Quantities (Straight Fertilizers):**
    - Urea: {recommendation.bags['Urea']} kg
    - SSP: {recommendation.bags['SSP']} kg
    - MOP: {recommendation.bags['MOP']} kg
    """

    # Combine into final prompt
    prompt = f"""
    You are an expert Agronomist specializing in the STCR (Soil Test Crop Response) methodology.
    
    Task: Analyze the following soil test report and calculated fertilizer dose. Provide a practical fertilizer application schedule and agronomic advice.
    
    {input_section}
    
    {calc_section}
    
    **Instructions for Output:**
    1. **Validate the Math (Briefly):** logical check if the calculated dose makes sense given the soil values (e.g., "Soil N is low, so high Urea requirement is justified").
    2. **Application Schedule:** Split the NPK application into stages (Basal, Vegetative, Flowering, etc.) appropriate for {data.crop}.
    3. **Micronutrient Correction:** If specific micros are low or if pH is abnormal, suggest corrective measures (e.g., Gypsum for sodic soil, Zinc sulphate for Zn deficiency).
    4. **Language:** Simple, clear English (or add a summary in Telugu/Hindi if requested, but stick to English for now).
    5. **Format:** Use Markdown with clear headings.
    """
    
    return prompt
