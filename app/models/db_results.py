from sqlalchemy import Column, ForeignKey, Integer, String, Float, Text
from sqlalchemy.orm import relationship
from app.database import Base


class Result(Base):
    __tablename__ = "results"

    id = Column(Integer, primary_key=True, index=True)

    experiment_id = Column(Integer, ForeignKey("experiments.id"),
                           nullable=False)

    yield_percentage = Column(Float, nullable=False)
    product_obtained = Column(String, nullable=False)
    purity = Column(Float, nullable=False)
    comments = Column(Text, nullable=True)

    experiment = relationship("Experiment", back_populates="results")
