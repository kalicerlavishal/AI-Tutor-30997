from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "AI Tutor"
    APP_VERSION: str = "1.0.0"

    MONGODB_URL: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "ai_tutor_db"

    model_config = SettingsConfigDict(env_file=".env",extra="ignore")

    GEMINI_API_KEY: str
    GEMINI_MODEL: str

    GEMINI_INPUT_PRICE_PER_MILLION: float = 0.0
    GEMINI_OUTPUT_PRICE_PER_MILLION: float = 0.0

    
settings = Settings()