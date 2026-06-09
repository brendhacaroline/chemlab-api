from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from app.database import Base


class Reagent(Base):
    __tablename__ = "reagents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    chemical_formula = Column(String, nullable=False)
    concentration = Column(Float, nullable=False)
    available_quantity = Column(Float, nullable=False)
    unit = Column(String, nullable=False)

    experiments = relationship("ExperimentReagent", back_populates="reagent")
