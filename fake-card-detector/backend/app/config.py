import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    DB_NAME: str = os.getenv("DB_NAME", "fakecard_db")

    JWT_SECRET: str = os.getenv("JWT_SECRET", "change-this-secret-in-prod")
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = int(os.getenv("JWT_EXPIRE_MINUTES", "1440"))

    ALLOWED_ORIGINS: list = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")

    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", "uploads")
    MAX_UPLOAD_MB: int = 8

    # weights used by verdict_service to combine signals, sum doesn't need to be 1
    # cnn weight stays 0 until a trained model is actually dropped into ml/saved_model
    WEIGHT_ELA: float = 0.45
    WEIGHT_METADATA: float = 0.20
    WEIGHT_OCR: float = 0.15
    WEIGHT_CNN: float = 0.20


settings = Settings()
