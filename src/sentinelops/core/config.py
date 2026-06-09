from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed app config, loaded from environment / .env."""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    llm_provider: str = "anthropic"          # anthropic | openai | google-gemini
    anthropic_api_key: str = ""
    openai_api_key: str = ""
    google_api_key: str = ""                 # from https://aistudio.google.com/apikey
    default_model: str = "claude-sonnet-4-6"


settings = Settings()
