from pathlib import Path
from faststream.rabbit import RabbitBroker
from pydantic_settings import BaseSettings, SettingsConfigDict
from apscheduler.schedulers.asyncio import AsyncIOScheduler

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    TOKEN: str
    DB_PASSWORD: str
    DB_USER: str
    DB_HOST: str
    DB_PORT: str
    DB_NAME: str
    DB_ECHO: bool = False
    WEBHOOK_URL: str = "/webhook"
    NGROK_URL: str
    APP_HOST: str
    APP_PORT: int
    ADMIN_ID: list
    BROKER_HOST: str = "localhost"
    TIME_LIST: list[str]

    @property
    def get_db_url(self) -> str:
        url = f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        return url

    @property
    def get_webhook_url(self) -> str:
        url = f"{self.NGROK_URL}{self.WEBHOOK_URL}"
        return url

    model_config = SettingsConfigDict(env_file=f"{BASE_DIR}/.env", extra="ignore")


settings = Settings()

broker = RabbitBroker(host=settings.BROKER_HOST)
scheduler = AsyncIOScheduler()
