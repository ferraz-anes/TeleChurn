from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


YesNo = Literal["Yes", "No"]


class CustomerProfile(BaseModel):
    model_config = ConfigDict(extra="forbid")

    senior_citizen: Literal[0, 1]
    partner: YesNo
    dependents: YesNo
    tenure: int = Field(ge=0, le=120)
    multiple_lines: YesNo
    internet_service: Literal["DSL", "Fiber optic", "No"]
    online_security: YesNo
    online_backup: YesNo
    device_protection: YesNo
    tech_support: YesNo
    streaming_tv: YesNo
    streaming_movies: YesNo
    contract: Literal["Month-to-month", "One year", "Two year"]
    paperless_billing: YesNo
    payment_method: Literal[
        "Bank transfer (automatic)",
        "Credit card (automatic)",
        "Electronic check",
        "Mailed check",
    ]
    monthly_charges: float = Field(ge=0, le=1000)
    total_charges: float = Field(ge=0, le=100000)


class PredictionResponse(BaseModel):
    prediction: Literal["No churn", "Churn"]
    churn_probability: float = Field(ge=0, le=1)
    threshold: float
    model_name: str


class HealthResponse(BaseModel):
    status: Literal["ok"]
    model_name: str
