
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from services.api.database import get_db, engine as db_engine, Base
from services.api import models, schemas, engine
from services.api.ai import prompts, client

# Create tables if not exist (Double check)
Base.metadata.create_all(bind=db_engine)

app = FastAPI(title="Vasundhara API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "api"}

@app.post("/analyze/manual", response_model=schemas.SoilTestResponse)
def analyze_manual(test_data: schemas.SoilTestCreate, db: Session = Depends(get_db)):
    # 1. Fetch STCR Constants
    constant = db.query(models.STCRConstant).filter(
        models.STCRConstant.crop == test_data.crop,
        models.STCRConstant.soil_type == test_data.soil_type
    ).first()

    if not constant:
        raise HTTPException(status_code=404, detail=f"No STCR constants found for Crop: {test_data.crop}, Soil: {test_data.soil_type}")

    # 2. Prepare Coefficients
    slope = {
        "N": constant.slope_n,
        "P": constant.slope_p,
        "K": constant.slope_k
    }
    intercept = {
        "N": constant.intercept_n,
        "P": constant.intercept_p,
        "K": constant.intercept_k
    }

    # 3. Calculate Target Yield 
    # TNAU equations usually target 50-70 q/ha for Rice. 
    # Let's use 60 q/ha for testing or maybe pass it in request later.
    target_yield = 60.0 

    # 4. Run Engine
    raw_dose = engine.calculate_stcr(
        target_yield=target_yield,
        stv_n=test_data.n,
        stv_p=test_data.p,
        stv_k=test_data.k,
        slope=slope,
        intercept=intercept
    )

    # 5. Convert to Bags
    bags = engine.get_fertilizer_bags(raw_dose["N"], raw_dose["P"], raw_dose["K"])

    # 6. Save Soil Test to DB (Optional)
    # ...

    # 7. Construct Response
    recommendation = schemas.FertilizerRecommendation(
        n_kg_ha=raw_dose["N"],
        p_kg_ha=raw_dose["P"],
        k_kg_ha=raw_dose["K"],
        bags=bags
    )
    
    # 7. Generate AI Advice
    prompt = prompts.generate_fertilizer_prompt(test_data, recommendation)
    advice = client.get_agronomic_advice(prompt)

    # 8. Construct Response
    return schemas.SoilTestResponse(
        id=None,
        recommendation=recommendation,
        advice=advice
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
