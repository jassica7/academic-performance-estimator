import os
from src.data_ingestion import DataIngestion
from src.data_validation import DataValidation
from src.data_transformation import DataTransformation
from src.model_selector import ModelSelector
from src.utils import save_object
from src.logger import get_logger

logger = get_logger()

def main():
    try:
        logger.info("Pipeline started.")

        # Step 1: Ingest data
        ingestion = DataIngestion()
        print("data path is:", ingestion.data_path)
        df = ingestion.load_data()

        # Step 2: Validate data
        validator = DataValidation(df)
        validator.run_all_validations()

        # Step 3: Transform data
        transformer = DataTransformation()
        X, y, preprocessor = transformer.transform_data(df)

        # Step 4: Train model
        selector = ModelSelector()
        model = selector.train_and_evaluate(X, y)

        # Step 5: Save model and transformer
        os.makedirs("artifacts", exist_ok=True)
        save_object("artifacts/model.pkl", model)
        save_object("artifacts/transformer.pkl", preprocessor)

        logger.info("Pipeline completed successfully.")

    except Exception as e:
        logger.error(f"Pipeline failed: {e}")

if __name__ == "__main__":
    main()