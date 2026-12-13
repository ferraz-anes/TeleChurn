# Customer Churn EDA and Model Practice Project

This is a small personal practice project covering exploratory data analysis,
data preprocessing, feature engineering, and a simple customer-churn
prediction API. It is intended for learning and demonstration, not production
use or real customer decision-making.

## Project overview

- Exploratory data analysis for customer churn patterns.
- Data cleaning, encoding, scaling, and train/test splitting.
- Feature engineering for tenure, contract, internet, and protective services.
- Logistic-regression training and threshold experiments.
- A FastAPI backend for churn predictions.
- A React/Vite frontend for submitting customer profiles.
- Unit tests for feature preparation and model loading.

## Model result

The logistic-regression baseline is evaluated on a held-out test partition.
Threshold tuning is performed only on training-validation data:

| Metric | Result |
|---|---:|
| Selected threshold | 0.33 |
| Validation F1 (churn) | 0.647 |
| Test precision (churn) | 0.549 |
| Test recall (churn) | 0.738 |
| Test F1 (churn) | 0.629 |
| Test ROC AUC | 0.846 |

The lower threshold favors recall over precision, so it is useful for an
intervention-oriented churn workflow but would require a cost review before
real-world deployment.

## EDA and preprocessing

The EDA examines data quality, feature distributions, class balance, and
relationships between customer attributes and churn. The preprocessing
pipeline handles missing or non-numeric values, removes the identifier and
low-signal fields, splits the data into training and test partitions, encodes
categorical features, and applies scaling fitted only on training data.

The processing notebook compares several probability thresholds rather than
automatically using 0.50. The goal was to explore the trade-off between
precision, recall, and F1 and improve the result for the positive `Churn`
class. The final saved threshold is 0.33.

The API uses embedded numeric-scaling parameters and does not require source or
processed CSV files to be present in this repository.

## Dataset notice

The practice dataset is the "Telco Customer Churn" dataset on Kaggle:

https://www.kaggle.com/datasets/blastchar/telco-customer-churn

Kaggle states: `Data files © Original Authors`. This repository does not claim
ownership of the dataset and does not grant a license to redistribute it.
Dataset CSV files are excluded with `data/` and `*.csv` rules in `.gitignore`.

To reproduce the notebooks, obtain the dataset yourself through Kaggle or run
`Scripts/DataImport.py`. Review and comply with the dataset terms before
downloading or using it.

The model artifact is included for demonstration and is loaded directly by the
API. It was trained using a practice dataset and should not be used for real
customer decisions.

## Run the API

From the repository root:

```powershell
python -m venv .venv
.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt
.\\.venv\\Scripts\\python.exe -m uvicorn App.main:app --reload
```

Interactive documentation is available at `http://127.0.0.1:8000/docs`.

## Run the frontend

From `UI/`:

```powershell
pnpm install
pnpm run dev
```

By default, Vite sends API requests to `http://127.0.0.1:8000`. For separate
hosting, set `VITE_API_BASE_URL` and configure `CORS_ORIGINS` as described in
`UI/README.md`.

## Run tests

```powershell
python -m unittest App/test_model_service.py
```

The tests use a synthetic profile and do not read or reproduce dataset rows.

## Project structure

```text
App/                 FastAPI service and model-loading code
EDA/                 Exploratory data analysis notebook
PreProcessing/       Cleaning and preprocessing notebook
Processing/          Model training and threshold experiments
Scripts/             Local Kaggle dataset download helper
Models/              Saved trained model artifact
UI/                  React/Vite frontend
data/                Local-only dataset location
```

## License

The source code is licensed under the
[PolyForm Noncommercial License 1.0.0](LICENSE). It permits noncommercial use,
personal study, research, educational use, and making changes for permitted
purposes. Commercial use requires separate permission from the copyright
holder.

This license applies to source code created for this project. It does not apply
to the Kaggle dataset or data-derived files, which are not distributed in this
repository. Confirm the dataset terms at the Kaggle source before redistribution
or reuse.
