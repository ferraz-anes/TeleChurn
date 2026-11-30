# Churn prediction UI

The React/Vite frontend calls the FastAPI service in `App/` for predictions.
The API preprocesses the customer profile and runs the saved Logistic
Regression artifact.

## Run locally

From the repository root, start the API:

```powershell
.\.venv\Scripts\python.exe -m uvicorn App.main:app --reload
```

In another terminal, start the UI:

```powershell
Set-Location UI
npm run dev
```

Vite forwards `/api` requests to `http://127.0.0.1:8000`. The API health check
is available at `/api/health`, and interactive API documentation is at `/docs`.

The backend expects `Models/logistic_regression.joblib` and the training
features in `data/Processed/X_train_encoded.csv`. The encoded training data is
used to reproduce the scaler fit in preprocessing; keep it alongside the model
artifact. For a separately hosted frontend, set `VITE_API_BASE_URL` to the API
origin and configure `CORS_ORIGINS` for that frontend origin.
