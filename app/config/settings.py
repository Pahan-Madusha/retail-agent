import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    VERIFY_TOKEN: str
    ACCESS_TOKEN: str
    PHONE_NUMBER_ID: str

    LLM_PROVIDER: str = "openai"
    LLM_MODEL: str = "gpt-4o-mini"
    OPENAI_API_KEY: str = ""

    CONTEXT_EXPIRY_MINUTES: int = 30

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
