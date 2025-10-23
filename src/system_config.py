from pydantic_settings import BaseSettings, SettingsConfigDict


class SystemConfig(BaseSettings):
    API_KEY: str
    API_SECRET: str
    TESTNET: str

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


config = SystemConfig()
