import os
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from App.model_service import ChurnModelService
from App.schemas import CustomerProfile, HealthResponse, PredictionResponse


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    app.state.model_service = ChurnModelService()
    yield


app = FastAPI(
    title="Customer Churn API",
    description="Predict customer churn using the trained Logistic Regression model.",
    version="1.0.0",
    lifespan=lifespan,
)

allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173,"
        "http://localhost:4173,http://127.0.0.1:4173",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.get("/api/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", model_name="Logistic Regression")


@app.post("/api/predict", response_model=PredictionResponse)
def predict(
    profile: CustomerProfile,
    request: Request,
) -> PredictionResponse:
    service: ChurnModelService = request.app.state.model_service
    return service.predict(profile)
