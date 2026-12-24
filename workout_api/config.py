import os

from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base: shared settings; secrets and URLs come from the environment."""
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET = os.environ.get("JWT_SECRET")  # required, no fallback
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")
    APP_MODE = os.environ.get("APP_MODE", "default")

class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///dev.db")

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"

class ProductionConfig(Config):
    DEBUG = False
    # DATABASE_URL is required in production; deliberately no dev fallback.
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")

config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}