from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.schemas import ResultCreate, ResultResponse
from app.database import get_db
from app import models


router = APIRouter(
    prefix="/experiments",
    tags=["Results"]
)

result_router = APIRouter(
    prefix="/results",
    tags=["Results"]
)


@router.post("/{experiment_id}/results", response_model=ResultResponse)
def create_result(
    experiment_id: int,
    result: ResultCreate,
    db: Session = Depends(get_db)
):
    experiment = db.query(models.Experiment).filter(
        models.Experiment.id == experiment_id).first()

    if experiment is None:
        raise HTTPException(status_code=404, detail="Experiment not found")

    new_result = models.Result(
        experiment_id=experiment_id,
        yield_percentage=result.yield_percentage,
        product_obtained=result.product_obtained,
        purity=result.purity,
        comments=result.comments
    )

    db.add(new_result)
    db.commit()
    db.refresh(new_result)

    return new_result


@router.get("/{experiment_id}/results", response_model=list[ResultResponse])
def get_results_from_experiment(
    experiment_id: int,
    db: Session = Depends(get_db)
):
    experiment = db.query(models.Experiment).filter(
        models.Experiment.id == experiment_id).first()

    if experiment is None:
        raise HTTPException(status_code=404, detail="Experiment not found")

    experiment_results = db.query(models.Result).filter(
        models.Result.experiment_id == experiment_id).all()

    return experiment_results


@result_router.put("/{result_id}", response_model=ResultResponse)
def update_result(
    result_id: int,
    updated_result: ResultCreate,
    db: Session = Depends(get_db)
):
    result = db.query(models.Result).filter(
        models.Result.id == result_id).first()

    if result is None:
        raise HTTPException(status_code=404, detail="Result not found")

    result.yield_percentage = updated_result.yield_percentage
    result.product_obtained = updated_result.product_obtained
    result.purity = updated_result.purity
    result.comments = updated_result.comments

    db.commit()
    db.refresh(result)

    return result


@result_router.delete("/{result_id}")
def delete_result(
    result_id: int,
    db: Session = Depends(get_db)
):
    result = db.query(models.Result).filter(
        models.Result.id == result_id).first()

    if result is None:
        raise HTTPException(status_code=404, detail="Result not found")

    db.delete(result)
    db.commit()

    return {"message": "Result successfully deleted."}
