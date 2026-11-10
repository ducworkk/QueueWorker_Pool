from dataclasses import dataclass
import os

@dataclass(frozen=True)
class Settings:
    app_name: str = "QueueWorker_Pool"
    env: str = os.getenv("APP_ENV", "production")
    batch_size: int = 150
    timeout_sec: float = 10.0
