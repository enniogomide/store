from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Store API"
    ROOT_PATH: str = "/"

    DATABASE_URL: str = "mongodb://localhost:27017/store"

    # model_config = SettingsConfigDict(
    #     env_file='.env',
    #     env_file_encoding='utf-8',
    #     case_sensitive=True,
    # )


settings = Settings()
