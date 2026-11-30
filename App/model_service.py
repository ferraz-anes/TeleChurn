from pathlib import Path

import joblib
import pandas as pd
from sklearn.preprocessing import StandardScaler

from App.schemas import CustomerProfile, PredictionResponse


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "Models" / "logistic_regression.joblib"
TRAINING_FEATURES_PATH = PROJECT_ROOT / "data" / "Processed" / "X_train_encoded.csv"

SCALED_COLUMNS = [
    "numerical__tenure",
    "numerical__MonthlyCharges",
    "numerical__TotalCharges",
]

BINARY_COLUMNS = {
    "partner": "binary__Partner",
    "dependents": "binary__Dependents",
    "multiple_lines": "binary__MultipleLines",
    "online_security": "binary__OnlineSecurity",
    "online_backup": "binary__OnlineBackup",
    "device_protection": "binary__DeviceProtection",
    "tech_support": "binary__TechSupport",
    "streaming_tv": "binary__StreamingTV",
    "streaming_movies": "binary__StreamingMovies",
    "paperless_billing": "binary__PaperlessBilling",
}

PROTECTIVE_SERVICES = (
    "online_security",
    "online_backup",
    "device_protection",
    "tech_support",
)

CONTRACT_CODES = {
    "Month-to-month": 0.0,
    "One year": 1.0,
    "Two year": 2.0,
}

TENURE_BAND_CODES = {
    "First month": 0.0,
    "Short term": 1.0,
    "Established": 2.0,
}


class ChurnModelService:
    def __init__(
        self,
        model_path: Path = MODEL_PATH,
        training_features_path: Path = TRAINING_FEATURES_PATH,
    ) -> None:
        if not model_path.is_file():
            raise FileNotFoundError(f"Trained model artifact not found: {model_path}")
        if not training_features_path.is_file():
            raise FileNotFoundError(
                f"Training feature data not found: {training_features_path}"
            )

        bundle = joblib.load(model_path)
        self.model = bundle["model"]
        self.feature_columns = list(bundle["feature_columns"])
        self.threshold = float(bundle.get("threshold", 0.5))

        if not hasattr(self.model, "predict_proba"):
            raise TypeError("The loaded model does not support probability predictions.")
        if not 0.0 < self.threshold < 1.0:
            raise ValueError("The saved model threshold must be between 0 and 1.")

        training_features = pd.read_csv(training_features_path)
        if set(training_features.columns) != set(self.feature_columns):
            raise ValueError(
                "Training feature columns do not match the saved model's feature schema."
            )
        if not set(SCALED_COLUMNS).issubset(self.feature_columns):
            raise ValueError("The saved model is missing expected numeric features.")

        self.input_scaler = StandardScaler().fit(training_features[SCALED_COLUMNS])

    def prepare_features(self, profile: CustomerProfile) -> pd.DataFrame:
        values: dict[str, float] = {
            column: float(getattr(profile, field) == "Yes")
            for field, column in BINARY_COLUMNS.items()
        }

        tenure_band = (
            "First month"
            if profile.tenure <= 1
            else "Short term"
            if profile.tenure <= 12
            else "Established"
        )
        values["contract__Contract"] = CONTRACT_CODES[profile.contract]
        values["tenure_band__tenure_band"] = TENURE_BAND_CODES[tenure_band]

        internet_services = ("DSL", "Fiber optic", "No")
        for service in internet_services:
            values[f"onehot__InternetService_{service}"] = float(
                profile.internet_service == service
            )

        payment_methods = (
            "Bank transfer (automatic)",
            "Credit card (automatic)",
            "Electronic check",
            "Mailed check",
        )
        for method in payment_methods:
            values[f"onehot__PaymentMethod_{method}"] = float(
                profile.payment_method == method
            )

        protective_service_count = sum(
            getattr(profile, service) == "Yes" for service in PROTECTIVE_SERVICES
        )
        values.update(
            {
                "numerical__SeniorCitizen": float(profile.senior_citizen),
                "numerical__tenure": float(profile.tenure),
                "numerical__MonthlyCharges": profile.monthly_charges,
                "numerical__TotalCharges": profile.total_charges,
                "numerical__is_first_month": float(profile.tenure == 1),
                "numerical__num_protective_services": float(
                    protective_service_count
                ),
                "numerical__has_internet": float(
                    profile.internet_service != "No"
                ),
            }
        )

        missing_columns = set(self.feature_columns).difference(values)
        if missing_columns:
            raise ValueError(
                "Unable to prepare model features: "
                + ", ".join(sorted(missing_columns))
            )

        features = pd.DataFrame(
            [{column: values[column] for column in self.feature_columns}],
            columns=self.feature_columns,
        )
        features.loc[:, SCALED_COLUMNS] = self.input_scaler.transform(
            features[SCALED_COLUMNS]
        )
        return features

    def predict(self, profile: CustomerProfile) -> PredictionResponse:
        features = self.prepare_features(profile)
        class_labels = [int(label) for label in self.model.classes_]
        churn_probability = float(
            self.model.predict_proba(features)[0][class_labels.index(1)]
        )
        prediction_value = int(churn_probability >= self.threshold)

        return PredictionResponse(
            prediction="Churn" if prediction_value == 1 else "No churn",
            churn_probability=churn_probability,
            threshold=self.threshold,
            model_name="Logistic Regression",
        )
