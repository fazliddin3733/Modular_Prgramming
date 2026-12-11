
import os
import logging
import joblib


# Project path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "Models")

os.makedirs(MODEL_DIR, exist_ok=True)


# Main logger
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(
            os.path.join(MODEL_DIR, "model.log"),
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


# Error logger
error_logger = logging.getLogger("error_logger")
error_logger.setLevel(logging.ERROR)
error_logger.propagate = False

error_handler = logging.FileHandler(
    os.path.join(MODEL_DIR, "error.log"),
    encoding="utf-8"
)

error_handler.setFormatter(
    logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )
)

error_logger.addHandler(error_handler)


# Save model function
def save_model(model, filename="random_forest.pkl"):

    try:
        model_path = os.path.join(MODEL_DIR, filename)

        joblib.dump(model, model_path)

        logger.info("Model successfully saved: %s", filename)

    except Exception:
        error_logger.exception("Error while saving model")
        raise
