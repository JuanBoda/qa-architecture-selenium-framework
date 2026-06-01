import os
from dataclasses import dataclass

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class DatabaseConfig:
    host: str = os.getenv("DB_HOST", "localhost")
    name: str = os.getenv("DB_NAME", "test_db")
    user: str = os.getenv("DB_USER", "user_test")
    password: str = os.getenv("DB_PASS", "password_test")
    port: int = int(os.getenv("DB_PORT", "5432"))


@dataclass(frozen=True)
class TestConfig:
    base_url: str = os.getenv("BASE_URL", "")
    timeout: int = int(os.getenv("SELENIUM_TIMEOUT", "10"))


db_config = DatabaseConfig()
test_config = TestConfig()
