import sys
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from src.logger import get_logger
from src.exception import CustomException

logger = get_logger()

class DataTransformation:
    def __init__(self):
        self.numeric_features = [
            'study_hours', 'attendance_percent', 'sleep_hours', 'screen_time'
        ]
        self.categorical_features = [
            'grasping_power', 'motivation_level', 'extra_curricular_load', 'internet_access'
        ]

    def get_preprocessor(self) -> ColumnTransformer:
        try:
            logger.info("Building preprocessing pipeline...")

            num_pipeline = Pipeline(steps=[
                ('scaler', StandardScaler())
            ])

            cat_pipeline = Pipeline(steps=[
                ('onehot', OneHotEncoder(handle_unknown='ignore', drop='first'))
            ])

            preprocessor = ColumnTransformer(transformers=[
                ('num', num_pipeline, self.numeric_features),
                ('cat', cat_pipeline, self.categorical_features)
            ])

            return preprocessor
        except Exception as e:
            logger.error(f"Error in get_preprocessor: {e}")
            raise CustomException(str(e), sys)

    def transform_data(self, df: pd.DataFrame):
        try:
            logger.info("Splitting features and target variable...")
            X = df.drop('final_score', axis=1)
            y = df['final_score']

            preprocessor = self.get_preprocessor()

            logger.info("Fitting and transforming features...")
            X_transformed = preprocessor.fit_transform(X)

            return X_transformed, y, preprocessor
        except Exception as e:
            logger.error(f"Error in transform_data: {e}")
            raise CustomException(str(e), sys)