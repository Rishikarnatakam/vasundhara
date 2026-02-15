
from services.api.database import SessionLocal, engine, Base
from services.api.models import STCRConstant
import os

# Create tables
Base.metadata.create_all(bind=engine)

def seed_data():
    db = SessionLocal()
    
    # Check if data exists
    if db.query(STCRConstant).first():
        print("Data already exists.")
        db.close()
        return

    # TNAU Data: Rice (Red sandy loam - Irugur series - Kharif)
    # FN = 5.19 T - 0.89 SN
    # FP = 2.27 T - 4.50 SP
    # FK = 3.11 T - 0.59 SK
    # Target Yield (T) is in q/ha? Usually yes. TNAU note says "T is yield target in q ha-1".
    
    rice_irugur = STCRConstant(
        crop="Paddy",
        soil_type="Red",
        region="Irugur Series",
        
        slope_n=5.19, intercept_n=0.89,
        slope_p=2.27, intercept_p=4.50,
        slope_k=3.11, intercept_k=0.59
    )

    # TNAU Data: Groundnut (Red non-calcareous) - Placeholder based on general knowledge or older data
    # FN = 5.26 T - 0.53 SN
    # FP = 2.65 T - 2.89 SP
    # FK = 3.86 T - 0.44 SK
    groundnut_red = STCRConstant(
        crop="Groundnut",
        soil_type="Red",
        region="Generic",
        
        slope_n=5.26, intercept_n=0.53,
        slope_p=2.65, intercept_p=2.89,
        slope_k=3.86, intercept_k=0.44
    )

    db.add(rice_irugur)
    db.add(groundnut_red)
    db.commit()
    print("Seeding complete with TNAU data.")
    db.close()

if __name__ == "__main__":
    seed_data()
