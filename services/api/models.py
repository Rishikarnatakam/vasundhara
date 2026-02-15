
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .database import Base

class Farmer(Base):
    __tablename__ = "farmers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    location = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    soil_tests = relationship("SoilTest", back_populates="farmer")

class SoilTest(Base):
    __tablename__ = "soil_tests"

    id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(Integer, ForeignKey("farmers.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Inputs
    crop = Column(String)
    soil_type = Column(String)
    
    # Nutrients
    n = Column(Float)
    p = Column(Float)
    k = Column(Float)
    ph = Column(Float)
    ec = Column(Float)
    oc = Column(Float)
    # Micros (optional, can be null)
    s = Column(Float, nullable=True)
    zn = Column(Float, nullable=True)
    fe = Column(Float, nullable=True)
    cu = Column(Float, nullable=True)
    mn = Column(Float, nullable=True)
    b = Column(Float, nullable=True)

    farmer = relationship("Farmer", back_populates="soil_tests")

class STCRConstant(Base):
    __tablename__ = "stcr_constants"

    id = Column(Integer, primary_key=True, index=True)
    crop = Column(String, index=True)
    soil_type = Column(String, index=True)
    region = Column(String, nullable=True) # E.g., District or Zone

    # STCR Linear Equation Coefficients: F = (Slope * T) - (Intercept * STV)
    
    # Nitrogen
    slope_n = Column(Float) 
    intercept_n = Column(Float)

    # Phosphorus
    slope_p = Column(Float)
    intercept_p = Column(Float)

    # Potassium
    slope_k = Column(Float)
    intercept_k = Column(Float)
