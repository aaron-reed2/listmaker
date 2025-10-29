from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "shoppinglist"
    ENV: str = "dev"
    DATABASE_URL: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/shoppinglist"
    JWT_SECRET: str = "CHANGE_ME"
    JWT_ALG: str = "HS256"
    FRONTEND_ORIGIN: str = "http://localhost:5173"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoidng="utf-8")

settings = Settings()
