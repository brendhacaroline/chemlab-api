from datetime import date
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.schemas import (
    ExperimentCreate,
    ExperimentResponse,
    ExperimentDetailResponse
)
from app.database import get_db
from app import models

router = APIRouter(
    prefix="/experiments",
    tags=["Experiments"]
)


@router.post("/", response_model=ExperimentResponse)
def create_experiment(
    experiment: ExperimentCreate,
    db: Session = Depends(get_db)
):
    new_experiment = models.Experiment(
        title=experiment.title,
        objective=experiment.objective,
        date=experiment.date,
        temperature=experiment.temperature,
        pressure=experiment.pressure,
        ph=experiment.ph,
        notes=experiment.notes
    )

    db.add(new_experiment)
    db.commit()
    db.refresh(new_experiment)

    return new_experiment


@router.get("/", response_model=list[ExperimentResponse])
def get_experiments(
    ph: float | None = None,
    temperature: float | None = None,
    min_temperature: float | None = None,
    max_temperature: float | None = None,
    experiment_date: date | None = None,
    reagent_id: int | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Experiment)

    if ph is not None:
        query = query.filter(models.Experiment.ph == ph)

    if temperature is not None:
        query = query.filter(models.Experiment.temperature == temperature)

    if min_temperature is not None:
        query = query.filter(models.Experiment.temperature >= min_temperature)

    if max_temperature is not None:
        query = query.filter(models.Experiment.temperature <= max_temperature)

    if experiment_date is not None:
        query = query.filter(models.Experiment.date == experiment_date)

    if reagent_id is not None:
        query = query.join(models.ExperimentReagent).filter(
            models.ExperimentReagent.reagent_id == reagent_id
        )

    return query.all()


@router.get("/{experiment_id}/details",
            response_model=ExperimentDetailResponse)
def get_experiment_details(
    experiment_id: int,
    db: Session = Depends(get_db)
):
    experiment = db.query(models.Experiment).filter(
        models.Experiment.id == experiment_id
    ).first()

    if experiment is None:
        raise HTTPException(status_code=404, detail="Experiment not found")

    reagents = []

    for item in experiment.reagents:
        reagents.append({
            "reagent_id": item.reagent_id,
            "name": item.reagent.name,
            "chemical_formula": item.reagent.chemical_formula,
            "quantity_used": item.quantity_used,
            "unit": item.unit
        })

    results = []

    for result in experiment.results:
        results.append({
            "id": result.id,
            "yield_percentage": result.yield_percentage,
            "product_obtained": result.product_obtained,
            "purity": result.purity,
            "comments": result.comments
        })

    return {
        "id": experiment.id,
        "title": experiment.title,
        "objective": experiment.objective,
        "date": experiment.date,
        "temperature": experiment.temperature,
        "pressure": experiment.pressure,
        "ph": experiment.ph,
        "notes": experiment.notes,
        "reagents": reagents,
        "results": results
    }


@router.get("/{experiment_id}", response_model=ExperimentResponse)
def get_experiment_by_id(
    experiment_id: int,
    db: Session = Depends(get_db)
):
    experiment = db.query(models.Experiment).filter(
        models.Experiment.id == experiment_id).first()

    if experiment is None:
        raise HTTPException(status_code=404, detail="Experiment not found")

    return experiment


@router.put("/{experiment_id}", response_model=ExperimentResponse)
def update_experiment(
    experiment_id: int,
    updated_experiment: ExperimentCreate,
    db: Session = Depends(get_db)
):
    experiment = db.query(models.Experiment).filter(
        models.Experiment.id == experiment_id).first()

    if experiment is None:
        raise HTTPException(status_code=404, detail="Experiment not found")

    experiment.title = updated_experiment.title
    experiment.objective = updated_experiment.objective
    experiment.date = update_experiment.date
    experiment.temperature = updated_experiment.temperature
    experiment.pressure = updated_experiment.pressure
    experiment.ph = updated_experiment.ph
    experiment.notes = updated_experiment.notes

    db.commit()
    db.refresh(experiment)

    return experiment


@router.delete("/{experiment_id}")
def delete_experiment(
    experiment_id: int,
    db: Session = Depends(get_db)
):
    experiment = db.query(models.Experiment).filter(
        models.Experiment.id == experiment_id).first()

    if experiment is None:
        raise HTTPException(status_code=404, detail="Experiment not found")

    db.delete(experiment)
    db.commit()

    return {"message": "Experiment deleted successfully"}
