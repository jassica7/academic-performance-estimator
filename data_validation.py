import sys
import pandas as pd
from src.logger import get_logger
from src.exception import CustomException

logger = get_logger()

class DataValidation:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.expected_columns = [
            'study_hours', 'attendance_percent', 'grasping_power',
            'motivation_level', 'sleep_hours', 'screen_time',
            'extra_curricular_load', 'internet_access', 'final_score'
        ]
        self.categorical_columns = {
            'grasping_power': ['slow', 'moderate', 'strong'],
            'motivation_level': ['low', 'medium', 'high'],
            'extra_curricular_load': ['yes', 'no'],
            'internet_access': ['yes', 'no']
        }

    def validate_columns(self):
        logger.info("Validating column names...")
        actual_cols = list(self.df.columns)
        if sorted(actual_cols) != sorted(self.expected_columns):
            raise CustomException(f"Column mismatch! Expected: {self.expected_columns}, Got: {actual_cols}", sys)
        logger.info("Column names are valid.")

    def validate_missing_values(self):
        logger.info("Checking for missing values...")
        if self.df.isnull().sum().sum() > 0:
            raise CustomException("Dataset contains missing values.", sys)
        logger.info("No missing values found.")

    def validate_categorical_values(self):
        logger.info("Validating categorical column values...")
        for col, valid_values in self.categorical_columns.items():
            invalid = self.df[~self.df[col].isin(valid_values)]
            if not invalid.empty:
                raise CustomException(f"Invalid values found in '{col}': {invalid[col].unique()}", sys)
        logger.info("All categorical values are valid.")

    def run_all_validations(self):
        self.validate_columns()
        self.validate_missing_values()
        self.validate_categorical_values()
        logger.info("All data validations passed.")
        return True