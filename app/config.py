from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str
    DATABASE_URL: str
    
    # Automatically loads variables from the .env file
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
