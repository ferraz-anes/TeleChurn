import kagglehub
import shutil
import os

path = kagglehub.dataset_download("blastchar/telco-customer-churn")

output_path = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "Raw",
    "RawDataset.csv",
)

os.makedirs(os.path.dirname(output_path), exist_ok=True)

dataset_file = os.path.join(path, "WA_Fn-UseC_-Telco-Customer-Churn.csv")

shutil.copy(dataset_file, output_path)

print("Dataset successfully saved to:", output_path)