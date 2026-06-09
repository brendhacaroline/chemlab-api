from datetime import date
from pydantic import BaseModel, Field
from typing import Optional


class ExperimentCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    objective: str = Field(..., min_length=5)
    date: date
    temperature: float = Field(..., ge=-273.15)
    pressure: float = Field(..., ge=0)
    ph: float = Field(..., ge=0, le=14)
    notes: Optional[str] = None


class ExperimentResponse(BaseModel):
    id: int
    title: str
    objective: str
    date: date
    temperature: float
    pressure: float
    ph: float
    notes: Optional[str] = None

    class Config:
        from_attributes = True


class ReagentCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    chemical_formula: str = Field(..., min_length=1, max_length=50)
    concentration: float = Field(..., ge=0)
    available_quantity: float = Field(..., ge=0)
    unit: str = Field(..., min_length=1, max_length=20)


class ReagentResponse(BaseModel):
    id: int
    name: str
    chemical_formula: str
    concentration: float
    available_quantity: float
    unit: str

    class Config:
        from_attributes = True


class ExperimentReagentCreate(BaseModel):
    reagent_id: int = Field(..., gt=0)
    quantity_used: float = Field(..., gt=0)
    unit: str = Field(..., min_length=1, max_length=20)


class ExperimentReagentResponse(BaseModel):
    id: int
    experiment_id: int
    reagent_id: int
    quantity_used: float
    unit: str

    class Config:
        from_attributes = True


class ExperimentReagentDetailResponse(BaseModel):
    id: int
    experiment_id: int
    reagent_id: int
    reagent_name: str
    chemical_formula: str
    quantity_used: float
    unit: str


class ExperimentDetailReagent(BaseModel):
    reagent_id: int
    name: str
    chemical_formula: str
    quantity_used: float
    unit: str


class ExperimentDetailResult(BaseModel):
    id: int
    yield_percentage: float
    product_obtained: str
    purity: float
    comments: Optional[str] = None


class ExperimentDetailResponse(BaseModel):
    id: int
    title: str
    objective: str
    date: date
    temperature: float
    pressure: float
    ph: float
    notes: Optional[str] = None
    reagents: list[ExperimentDetailReagent]
    results: list[ExperimentDetailResult]


class ResultCreate(BaseModel):
    yield_percentage: float = Field(..., ge=0, le=100)
    product_obtained: str = Field(..., min_length=2, max_length=100)
    purity: float = Field(..., ge=0, le=100)
    comments: Optional[str] = None


class ResultResponse(BaseModel):
    id: int
    experiment_id: int
    yield_percentage: float
    product_obtained: str
    purity: float
    comments: Optional[str] = None

    class Config:
        from_attributes = True
