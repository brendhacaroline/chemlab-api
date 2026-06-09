from fastapi import FastAPI
from app.routers import experiments, reagents, experiment_reagents, results

"""alembic usa os models"""
# from app.database import engine, Base
# from app import models


"""Linha removidada pois o alembic controla a estrutura da base"""
# Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="ChemLab API",
    description="An API for chemical data and analysis",
    version="1.0.0"
)


app.include_router(experiments.router)
app.include_router(reagents.router)
app.include_router(experiment_reagents.router)
app.include_router(results.router)
app.include_router(results.result_router)


@app.get("/")
def home():
    return {
        "message": "ChemLab API is working",
        "docs": "Access /docs for testing the endpoints"
    }
