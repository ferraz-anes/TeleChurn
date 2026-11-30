import unittest

import numpy as np
import pandas as pd

from App.model_service import ChurnModelService, PROJECT_ROOT
from App.schemas import CustomerProfile


class ChurnModelServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.service = ChurnModelService()
        raw_row = pd.read_csv(
            PROJECT_ROOT / "data" / "Processed" / "X_train.csv"
        ).iloc[0]
        cls.profile = CustomerProfile(
            senior_citizen=int(raw_row["SeniorCitizen"]),
            partner=raw_row["Partner"],
            dependents=raw_row["Dependents"],
            tenure=int(raw_row["tenure"]),
            multiple_lines=raw_row["MultipleLines"],
            internet_service=raw_row["InternetService"],
            online_security=raw_row["OnlineSecurity"],
            online_backup=raw_row["OnlineBackup"],
            device_protection=raw_row["DeviceProtection"],
            tech_support=raw_row["TechSupport"],
            streaming_tv=raw_row["StreamingTV"],
            streaming_movies=raw_row["StreamingMovies"],
            contract=raw_row["Contract"],
            paperless_billing=raw_row["PaperlessBilling"],
            payment_method=raw_row["PaymentMethod"],
            monthly_charges=float(raw_row["MonthlyCharges"]),
            total_charges=float(raw_row["TotalCharges"]),
        )

    def test_preprocessing_matches_notebook_training_row(self) -> None:
        expected = pd.read_csv(
            PROJECT_ROOT / "data" / "Processed" / "X_train_scaled.csv"
        ).loc[[0], self.service.feature_columns]
        actual = self.service.prepare_features(self.profile)

        np.testing.assert_allclose(actual.to_numpy(), expected.to_numpy(), rtol=0, atol=1e-10)

    def test_prediction_matches_saved_model_training_example(self) -> None:
        prediction = self.service.predict(self.profile)

        self.assertEqual(prediction.prediction, "Churn")
        self.assertAlmostEqual(prediction.churn_probability, 0.33939180759912124, places=10)
        self.assertAlmostEqual(prediction.threshold, 0.33, places=2)


if __name__ == "__main__":
    unittest.main()
