from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class ExperimentReagent(Base):
    __tablename__ = "experiment_reagents"

    id = Column(Integer, primary_key=True, index=True)

    experiment_id = Column(Integer, ForeignKey("experiments.id"),
                           nullable=False)
    reagent_id = Column(Integer, ForeignKey("reagents.id"), nullable=False)

    quantity_used = Column(Float, nullable=False)
    unit = Column(String, nullable=False)

    experiment = relationship("Experiment", back_populates="reagents")
    reagent = relationship("Reagent", back_populates="experiments")
