import os


class BaseConfig:
    PAGE_SIZE_MAX = 20
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only")


class DevConfig(BaseConfig):
    DEBUG = True


class TestConfig(BaseConfig):
    TESTING = True


class ProdConfig(BaseConfig):
    DEBUG = False


CONFIGS = {"dev": DevConfig, "test": TestConfig, "prod": ProdConfig}
