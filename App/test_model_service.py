import unittest

from App.model_service import ChurnModelService
from App.schemas import CustomerProfile


class ChurnModelServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.service = ChurnModelService()
        cls.profile = CustomerProfile(
            senior_citizen=0,
            partner="Yes",
            dependents="No",
            tenure=12,
            multiple_lines="No",
            internet_service="DSL",
            online_security="Yes",
            online_backup="No",
            device_protection="Yes",
            tech_support="Yes",
            streaming_tv="No",
            streaming_movies="No",
            contract="One year",
            paperless_billing="Yes",
            payment_method="Mailed check",
            monthly_charges=70.0,
            total_charges=840.0,
        )

    def test_preprocessing_is_numeric_and_complete(self) -> None:
        actual = self.service.prepare_features(self.profile)
        self.assertEqual(list(actual.columns), self.service.feature_columns)
        self.assertFalse(actual.isna().any().any())
        self.assertTrue(actual.to_numpy().dtype.kind in "ifu")

    def test_prediction_returns_saved_model_schema(self) -> None:
        prediction = self.service.predict(self.profile)
        self.assertIn(prediction.prediction, ("Churn", "No churn"))
        self.assertGreaterEqual(prediction.churn_probability, 0.0)
        self.assertLessEqual(prediction.churn_probability, 1.0)
        self.assertEqual(prediction.threshold, 0.53)


if __name__ == "__main__":
    unittest.main()
