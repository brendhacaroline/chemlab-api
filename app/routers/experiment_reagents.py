from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.schemas import (
    ExperimentReagentCreate,
    ExperimentReagentResponse,
    ExperimentReagentDetailResponse
)
from app.database import get_db
from app import models

router = APIRouter(
    prefix="/experiments",
    tags=["Experiment Reagents"]
)


@router.post("/{experiment_id}/reagents",
             response_model=ExperimentReagentResponse)
def add_reagent_to_experiment(
    experiment_id: int,
    experiment_reagent: ExperimentReagentCreate,
    db: Session = Depends(get_db)
):
    experiment = db.query(models.Experiment).filter(
        models.Experiment.id == experiment_id).first()

    if experiment is None:
        raise HTTPException(status_code=404, detail="Experiment not found")

    reagent = db.query(models.Reagent).filter(
        models.Reagent.id ==
        experiment_reagent.reagent_id).first()

    if reagent is None:
        raise HTTPException(status_code=404, detail="Reagent not found")

    new_experiment_reagent = models.ExperimentReagent(
        experiment_id=experiment_id,
        reagent_id=experiment_reagent.reagent_id,
        quantity_used=experiment_reagent.quantity_used,
        unit=experiment_reagent.unit
    )

    db.add(new_experiment_reagent)
    db.commit()
    db.refresh(new_experiment_reagent)

    return new_experiment_reagent


@router.get("/{experiment_id}/reagents",
            response_model=list[ExperimentReagentDetailResponse])
def get_reagents_from_experiment(
    experiment_id: int,
    db: Session = Depends(get_db)
):
    experiment = db.query(models.Experiment).filter(
        models.Experiment.id == experiment_id).first()

    if experiment is None:
        raise HTTPException(status_code=404, detail="Experiment not found")

    experiment_reagents = db.query(models.ExperimentReagent).filter(
        models.ExperimentReagent.experiment_id == experiment_id).all()

    response = []

    for item in experiment_reagents:
        response.append({
            "id": item.id,
            "experiment_id": item.experiment_id,
            "reagent_id": item.reagent_id,
            "reagent_name": item.reagent.name,
            "chemical_formula": item.reagent.chemical_formula,
            "quantity_used": item.quantity_used,
            "unit": item.unit
        })

    return response
