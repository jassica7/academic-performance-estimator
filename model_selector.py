import sys
import numpy as np
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
from src.logger import get_logger
from src.exception import CustomException

logger = get_logger()

class ModelSelector:
    def __init__(self):
        self.models = {
            "LinearRegression": LinearRegression(),
            "Ridge": Ridge(),
            "RandomForest": RandomForestRegressor()
        }

    def train_and_evaluate(self, X, y):
        try:
            logger.info("Training and evaluating models...")
            best_model = None
            best_score = -np.inf
            best_model_name = None

            for name, model in self.models.items():
                model.fit(X, y)
                predictions = model.predict(X)
                score = r2_score(y, predictions)
                logger.info(f"{name} R² Score: {score:.4f}")
                
                if score > best_score:
                    best_score = score
                    best_model = model
                    best_model_name = name

            logger.info(f"Best model: {best_model_name} with R² Score: {best_score:.4f}")
            return best_model
        except Exception as e:
            logger.error(f"Model training failed: {e}")
            raise CustomException(str(e), sys)