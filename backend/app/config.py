from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str =  "postgresql+psycopg2://portfolio_user:naheem123@localhost:5432/portfolio_db"
    # API
    API_TITLE: str = "Portfolio Recommendation System"
    API_VERSION: str = "1.0.0"
    
    # CORS
    ALLOWED_ORIGINS: list = ["http://localhost:3000", "http://localhost:5000"]
    
    # ML Model
    MODEL_PATH: str = "./app/ml/models/"

    class Config:
        env_file = ".env"


settings = Settings()
