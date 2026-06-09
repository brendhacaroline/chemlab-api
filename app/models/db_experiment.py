from sqlalchemy import Column, Date, Integer, String, Float, Text
from sqlalchemy.orm import relationship
from app.database import Base


class Experiment(Base):
    __tablename__ = "experiments"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    objective = Column(Text, nullable=False)
    date = Column(Date, nullable=False)
    temperature = Column(Float, nullable=False)
    pressure = Column(Float, nullable=False)
    ph = Column(Float, nullable=False)
    notes = Column(Text, nullable=True)

    reagents = relationship("ExperimentReagent", back_populates="experiment")
    results = relationship("Result", back_populates="experiment")
