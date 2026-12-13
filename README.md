<div align="center">
  <img src="./Assets/logo.png" alt="TeleChurn logo" width="520">

  # TeleChurn

  **EDA · preprocessing · machine learning · FastAPI · React**

  [![CI](https://github.com/ferraz-anes/TeleChurn/actions/workflows/ci.yml/badge.svg)](https://github.com/ferraz-anes/TeleChurn/actions/workflows/ci.yml)
  [![License](https://img.shields.io/badge/license-PolyForm%20NC-blueviolet)](LICENSE)
  [![Python](https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white)](requirements.txt)
  [![React](https://img.shields.io/badge/react-19-61DAFB?logo=react&logoColor=20232A)](UI/package.json)

</div>

---

## About this project

TeleChurn is a small practice project demonstrating an end-to-end customer
churn workflow. I explored the data, prepared and engineered features, trained
and evaluated a logistic regression model, tuned a classification threshold,
and deployed the result through FastAPI and a React/Vite dashboard.

> [!NOTE]
> This repository is for learning and demonstration. It is not intended for
> real-world customer decisions or production use.

<details open>
<summary><strong>Explore the workflow</strong></summary>

```mermaid
flowchart LR
  A[EDA notebook] --> B[Data cleaning]
  B --> C[Encoding & scaling]
  C --> D[Model training]
  D --> E[Threshold tuning]
  E --> F[Saved model]
  F --> G[FastAPI]
  G --> H[React dashboard]
```

</details>

---

## Project highlights

| Area | Implementation |
|---|---|
| Exploratory analysis | Data quality, distributions, class balance, bivariate relationships |
| Preprocessing | Cleaning, train/test split, categorical encoding, training-only scaling |
| Feature engineering | Tenure bands, contract codes, internet/payment indicators, service counts |
| Model | Logistic regression with validation-based threshold selection |
| Backend | FastAPI prediction API with Pydantic validation |
| Frontend | Responsive React/Vite customer intelligence dashboard |
| Quality | Synthetic-profile unit tests and GitHub Actions CI |

---

## Model performance

The model was evaluated once on a held-out test partition. Classification
threshold tuning was performed only on training-validation data.

<div align="center">

| <sub>Metric</sub> | <sub>Result</sub> | <sub>What it means</sub> |
|:---|---:|---|
| Threshold | **0.53** | Balances validation F1 and recall |
| Accuracy | **77.8%** | 1,096 of 1,409 test customers correct |
| ROC AUC | **0.8465** | Strong class ranking ability |
| Churn precision | **56.4%** | 267 of 473 churn predictions were correct |
| Churn recall | **71.4%** | 267 of 374 churners were identified |
| Churn F1 | **0.6305** | Balance between precision and recall |

</div>

<details>
<summary><strong>Why use a 0.53 threshold?</strong></summary>

I tested thresholds from **0.05 to 0.95**, selecting the threshold that
maximized churn F1 on validation data, with recall used as a tie-breaker.

- Lower thresholds catch more likely churners.
- Lower thresholds also create more false alarms.
- The test partition was kept unseen until final evaluation.
- A real deployment would compare the cost of missing a churner against the
  cost of contacting a false positive.

</details>

---

## Screenshots

<details open>
<summary><strong>Dashboard views</strong></summary>

The React interface includes:

- An overview of test-set metrics
- A prediction breakdown with the confusion matrix
- A customer-profile form
- A live churn probability result
- A detailed model-performance report

</details>

---

## Repository structure

<details open>
<summary><strong>Explore the folders</strong></summary>

```text
Assets/             Logo and project branding
App/                FastAPI app, model service, schemas, and tests
EDA/                Exploratory data analysis notebook
PreProcessing/      Data cleaning and preprocessing notebook
Processing/         Model training and threshold-experiment notebook
Models/             Saved logistic-regression artifact
Scripts/            Kaggle dataset download helper
UI/                 React/Vite dashboard
.github/workflows/  GitHub Actions CI
```

</details>

---

## Run the API

```powershell
python -m venv .venv
.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt
.\\.venv\\Scripts\\python.exe -m uvicorn App.main:app --reload
```

Open **http://127.0.0.1:8000/docs** for the interactive API documentation.

## Run the dashboard

```powershell
Set-Location UI
pnpm install
pnpm run dev
```

The dashboard uses `http://127.0.0.1:8000` by default. For separate hosting,
set `VITE_API_BASE_URL` and configure `CORS_ORIGINS`.

<details>
<summary><strong>Run the tests</strong></summary>

```powershell
python -m unittest App/test_model_service.py
```

The tests use a synthetic customer profile and do not read or reproduce
restricted dataset rows.

</details>

---

## Dataset notice

The practice dataset is
[Telco Customer Churn on Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn).

Kaggle states: `Data files © Original Authors`. This repository does not claim
ownership of the dataset and does not grant redistribution rights. CSV files
are intentionally excluded.

To reproduce the notebooks, obtain the dataset directly from Kaggle or run
[Scripts/DataImport.py](Scripts/DataImport.py). Review and comply with the
dataset terms before downloading or using it.

---

## License

The source code is available under the
[PolyForm Noncommercial License 1.0.0](LICENSE).

- Personal, educational, research, and organizational noncommercial use is permitted.
- Commercial use requires separate permission from the copyright holder.
- The license applies to repository source code, not to the original dataset.
