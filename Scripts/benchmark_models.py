import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder, StandardScaler
from sklearn.calibration import CalibratedClassifierCV


ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "Raw" / "RawDataset.csv"
MODEL_PATH = ROOT / "Models" / "logistic_regression.joblib"
RESULTS_PATH = ROOT / "model_comparison_results.json"

NUMERIC_COLUMNS = ["numerical__tenure", "numerical__MonthlyCharges", "numerical__TotalCharges"]


def load_features():
    if not RAW_PATH.is_file():
        raise FileNotFoundError(
            f"Missing {RAW_PATH}. Run python Scripts/DataImport.py first."
        )

    df = pd.read_csv(RAW_PATH)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0.0)
    df["Churn"] = (df["Churn"] == "Yes").astype(int)
    df = df.drop(columns=["customerID", "gender", "PhoneService"], errors="ignore")

    df["MultipleLines"] = df["MultipleLines"].replace("No phone service", "No")
    internet_addons = [
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
    ]
    df[internet_addons] = df[internet_addons].replace("No internet service", "No")

    df["is_first_month"] = (df["tenure"] == 1).astype(int)
    df["num_protective_services"] = df[
        ["OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport"]
    ].eq("Yes").sum(axis=1)
    df["has_internet"] = (df["InternetService"] != "No").astype(int)
    df["tenure_band"] = np.select(
        [df["tenure"] <= 1, df["tenure"] <= 12],
        [0, 1],
        default=2,
    )

    binary_columns = [
        "Partner",
        "Dependents",
        "MultipleLines",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies",
        "PaperlessBilling",
    ]
    for column in binary_columns:
        df[column] = df[column].map({"Yes": 1, "No": 0})
    df["SeniorCitizen"] = df["SeniorCitizen"].astype(int)

    contract_categories = [["Month-to-month", "One year", "Two year"]]
    contract_encoder = OrdinalEncoder(categories=contract_categories)
    df["Contract"] = contract_encoder.fit_transform(df[["Contract"]])

    feature_df = df.drop(columns=["Churn"])
    feature_df = pd.get_dummies(
        feature_df,
        columns=["InternetService", "PaymentMethod"],
        dtype=float,
    )
    feature_df = feature_df.rename(
        columns={
            column: f"numerical__{column}"
            for column in ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]
        }
    )
    feature_df = feature_df.rename(
        columns={
            column: f"binary__{column}"
            for column in binary_columns
        }
    )
    feature_df = feature_df.rename(
        columns={
            "Contract": "contract__Contract",
            "tenure_band": "tenure_band__tenure_band",
            "is_first_month": "numerical__is_first_month",
            "num_protective_services": "numerical__num_protective_services",
            "has_internet": "numerical__has_internet",
        }
    )
    feature_df = feature_df.rename(
        columns={
            column: f"onehot__{column}"
            for column in feature_df.columns
            if column.startswith(("InternetService_", "PaymentMethod_"))
        }
    )

    y = df["Churn"]
    X = feature_df.astype(float)
    return X, y


def tune_threshold(y_true, probabilities):
    candidates = np.arange(0.05, 0.951, 0.005)
    results = []
    for threshold in candidates:
        predictions = (probabilities >= threshold).astype(int)
        results.append(
            {
                "threshold": round(float(threshold), 3),
                "precision": precision_score(y_true, predictions, zero_division=0),
                "recall": recall_score(y_true, predictions, zero_division=0),
                "f1": f1_score(y_true, predictions, zero_division=0),
            }
        )
    return max(results, key=lambda row: (row["f1"], row["recall"], row["precision"]))


def evaluate(y_true, probabilities, threshold):
    predictions = (probabilities >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, predictions, labels=[0, 1]).ravel()
    return {
        "accuracy": accuracy_score(y_true, predictions),
        "precision": precision_score(y_true, predictions, zero_division=0),
        "recall": recall_score(y_true, predictions, zero_division=0),
        "f1": f1_score(y_true, predictions, zero_division=0),
        "roc_auc": roc_auc_score(y_true, probabilities),
        "confusion_matrix": {
            "tn": int(tn),
            "fp": int(fp),
            "fn": int(fn),
            "tp": int(tp),
        },
    }


def main(save_model: bool = False):
    X, y = load_features()
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    scaler = StandardScaler()
    X_train_scaled = X_train.copy()
    X_test_scaled = X_test.copy()
    X_train_scaled[NUMERIC_COLUMNS] = scaler.fit_transform(X_train_scaled[NUMERIC_COLUMNS])
    X_test_scaled[NUMERIC_COLUMNS] = scaler.transform(X_test_scaled[NUMERIC_COLUMNS])

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    candidates = [
        (
            "logistic_regression",
            LogisticRegression(max_iter=2000, random_state=42),
            {
                "C": [0.01, 0.1, 1.0, 10.0, 100.0],
                "class_weight": [None, "balanced", {0: 1, 1: 2}],
                "solver": ["lbfgs"],
            },
            X_train_scaled,
            X_test_scaled,
        ),
        (
            "random_forest",
            RandomForestClassifier(random_state=42, n_jobs=-1),
            {
                "n_estimators": [300, 600],
                "max_depth": [None, 8, 12],
                "min_samples_leaf": [1, 3],
                "class_weight": [None, "balanced"],
                "max_features": ["sqrt", 0.8],
            },
            X_train,
            X_test,
        ),
        (
            "hist_gradient_boosting",
            HistGradientBoostingClassifier(random_state=42),
            {
                "learning_rate": [0.03, 0.05, 0.1],
                "max_leaf_nodes": [15, 31, 63],
                "l2_regularization": [0.0, 1.0, 5.0],
            },
            X_train,
            X_test,
        ),
        (
            "calibrated_logistic",
            CalibratedClassifierCV(
                LogisticRegression(
                    C=10.0,
                    class_weight={0: 1, 1: 2},
                    max_iter=2000,
                    random_state=42,
                ),
                cv=5,
                method="sigmoid",
            ),
            {"method": ["sigmoid", "isotonic"]},
            X_train_scaled,
            X_test_scaled,
        ),
    ]

    benchmark = []
    fitted_models = {}
    for name, estimator, parameters, train_features, test_features in candidates:
        search = GridSearchCV(
            estimator,
            parameters,
            scoring={"roc_auc": "roc_auc", "f1": "f1", "recall": "recall"},
            refit="f1",
            cv=cv,
            n_jobs=-1,
        )
        search.fit(train_features, y_train)
        fitted_models[name] = (search.best_estimator_, train_features, test_features)
        cv_row = search.cv_results_
        best_index = search.best_index_
        benchmark.append(
            {
                "model": name,
                "parameters": search.best_params_,
                "cv_roc_auc": cv_row["mean_test_roc_auc"][best_index],
                "cv_f1": cv_row["mean_test_f1"][best_index],
                "cv_recall": cv_row["mean_test_recall"][best_index],
            }
        )

    winner_name = max(benchmark, key=lambda row: (row["cv_f1"], row["cv_roc_auc"]))["model"]
    winner, train_features, test_features = fitted_models[winner_name]

    from sklearn.model_selection import cross_val_predict

    oof_probabilities = cross_val_predict(
        winner,
        train_features,
        y_train,
        cv=cv,
        method="predict_proba",
        n_jobs=-1,
    )[:, 1]
    threshold_result = tune_threshold(y_train, oof_probabilities)

    winner.fit(train_features, y_train)
    test_probabilities = winner.predict_proba(test_features)[:, 1]
    test_metrics = evaluate(y_test, test_probabilities, threshold_result["threshold"])

    output = {
        "benchmark": benchmark,
        "winner": winner_name,
        "validation_threshold": threshold_result,
        "held_out_test": test_metrics,
        "feature_columns": list(X.columns),
        "test_rows": len(y_test),
        "training_rows": len(y_train),
        "scaler_means": {
            column: float(scaler.mean_[index])
            for index, column in enumerate(NUMERIC_COLUMNS)
        },
        "scaler_scales": {
            column: float(scaler.scale_[index])
            for index, column in enumerate(NUMERIC_COLUMNS)
        },
    }
    RESULTS_PATH.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print(json.dumps(output, indent=2))

    if save_model:
        bundle = {
            "model": winner,
            "feature_columns": list(X.columns),
            "target_mapping": {"No": 0, "Yes": 1},
            "threshold": threshold_result["threshold"],
            "model_name": winner_name,
            "scaler_means": output["scaler_means"],
            "scaler_scales": output["scaler_scales"],
        }
        MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(bundle, MODEL_PATH)
        print(f"Saved model to: {MODEL_PATH}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--save-model", action="store_true")
    args = parser.parse_args()
    main(save_model=args.save_model)
