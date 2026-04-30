import os
import joblib
import pandas as pd
from src.exception import CustomException
import sys

def save_object(file_path: str, obj) -> None:
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        joblib.dump(obj, file_path)
    except Exception as e:
        raise CustomException(f"Failed to save object at {file_path}", sys) from e

def load_object(file_path: str):
    try:
        return joblib.load(file_path)
    except Exception as e:
        raise CustomException(f"Failed to load object from {file_path}", sys) from e

def read_csv_data(file_path: str) -> pd.DataFrame:
    try:
        return pd.read_csv(file_path)
    except Exception as e:
        raise CustomException(f"Unable to read CSV at {file_path}", sys) from e