from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Global Ultra 360 Pro API"
    secret_key: str = "dev-only-change-this-secret"
    access_token_expire_minutes: int = 720
    database_url: str = "sqlite:///./global_ultra.db"
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
