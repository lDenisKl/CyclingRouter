import os
from dotenv import load_dotenv

load_dotenv()


class DefaultConfig:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-insecure-key")
    DATABASE_URL = os.getenv("DATABASE_URL")
    SQLALCHEMY_POOL_PRE_PING = True
    SQLALCHEMY_POOL_SIZE = 5
    SQLALCHEMY_MAX_OVERFLOW = 10
    TESTING = False


class TestingConfig(DefaultConfig):
    TESTING = True
    DATABASE_URL = None


class ProductionConfig(DefaultConfig):
    pass


config_by_name = {
    "default": DefaultConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
