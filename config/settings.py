from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    APP_NAME: str = "CloudPulse"
    DEBUG: bool = False
    KAFKA_BOOTSTRAP_SERVERS: str = "localhost:9092"
    KAFKA_IDENTITY_TOPIC: str = "identity-events"
    KAFKA_ANOMALY_TOPIC: str = "anomaly-alerts"
    GCP_PROJECT_ID: str = ""
    GCP_REGION: str = "us-central1"
    N8N_WEBHOOK_URL: str = ""
    DATABASE_URL: str = "postgresql://user:pass@localhost/cloudpulse"
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings() -> Settings:
    return Settings()
