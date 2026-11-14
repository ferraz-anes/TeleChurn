import kagglehub
import pandas as pd
import shutil
import os

path = kagglehub.dataset_download("blastchar/telco-customer-churn")

output_path = "../Data/Raw/RawDataset.csv"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

dataset_file = os.path.join(path, "WA_Fn-UseC_-Telco-Customer-Churn.csv")

shutil.copy(dataset_file, output_path)

print("Dataset successfully saved to:", output_path)