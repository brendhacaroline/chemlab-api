from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.schemas import ReagentCreate, ReagentResponse
from app.database import get_db
from app import models

router = APIRouter(
    prefix="/reagents",
    tags=["Reagents"]
)


@router.post("/", response_model=ReagentResponse)
def create_reagent(
    reagent: ReagentCreate,
    db: Session = Depends(get_db)
):
    new_reagent = models.Reagent(
        name=reagent.name,
        chemical_formula=reagent.chemical_formula,
        concentration=reagent.concentration,
        available_quantity=reagent.available_quantity,
        unit=reagent.unit
    )

    db.add(new_reagent)
    db.commit()
    db.refresh(new_reagent)

    return new_reagent


@router.get("/", response_model=list[ReagentResponse])
def get_reagents(
    name: str | None = None,
    chemical_formula: str | None = None,
    unit: str | None = None,
    min_quantity: float | None = None,
    max_quantity: float | None = None,
    min_concentration: float | None = None,
    max_concentration: float | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Reagent)

    if name is not None:
        query = query.filter(models.Reagent.name.ilike(f"%{name}%"))

    if chemical_formula is not None:
        query = query.filter(
            models.Reagent.chemical_formula.ilike(f"%{chemical_formula}%"))

    if unit is not None:
        query = query.filter(models.Reagent.unit == unit)

    if min_quantity is not None:
        query = query.filter(models.Reagent.available_quantity >= min_quantity)

    if max_quantity is not None:
        query = query.filter(models.Reagent.available_quantity <= max_quantity)

    if min_concentration is not None:
        query = query.filter(models.Reagent.concentration >= min_concentration)

    if max_concentration is not None:
        query = query.filter(models.Reagent.concentration <= max_concentration)

    return query.all()


@router.get("/{reagent_id}", response_model=ReagentResponse)
def get_reagent_by_id(
    reagent_id: int,
    db: Session = Depends(get_db)
):
    reagent = db.query(models.Reagent).filter(
        models.Reagent.id == reagent_id).first()

    if reagent is None:
        raise HTTPException(status_code=404, detail="Reagent not found")

    return reagent


@router.put("/{reagent_id}", response_model=ReagentResponse)
def update_reagent(
    reagent_id: int,
    updated_reagent: ReagentCreate,
    db: Session = Depends(get_db)
):
    reagent = db.query(models.Reagent).filter(
        models.Reagent.id == reagent_id).first()

    if reagent is None:
        raise HTTPException(status_code=404, detail="Reagent not found")

    reagent.name = updated_reagent.name
    reagent.chemical_formula = updated_reagent.chemical_formula
    reagent.concentration = updated_reagent.concentration
    reagent.available_quantity = updated_reagent.available_quantity
    reagent.unit = updated_reagent.unit

    db.commit()
    db.refresh(reagent)

    return reagent


@router.delete("/{reagent_id}")
def delete_reagent(
    reagent_id: int,
    db: Session = Depends(get_db)
):
    reagent = db.query(models.Reagent).filter(
        models.Reagent.id == reagent_id).first()

    if reagent is None:
        raise HTTPException(status_code=404, detail="Reagent not found")

    db.delete(reagent)
    db.commit()

    return {"detail": "Reagent deleted successfully"}
