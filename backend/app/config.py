from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """应用配置（占位）。

    - 通过环境变量或 `.env` 注入
    - 这里仅定义 key，不在骨架阶段做复杂校验/分环境覆盖
    """

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    env: str = "dev"
    app_name: str = "CSG Backend"

    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/csg"

    redis_url: str = "redis://localhost:6379/0"
    celery_broker_url: str = "redis://localhost:6379/1"
    celery_result_backend: str = "redis://localhost:6379/2"

    jwt_secret: str = "change-me"
    jwt_alg: str = "HS256"

    # SSO placeholders
    sso_auth_url: str = "https://sso.example.com/oauth/authorize"
    sso_token_url: str = "https://sso.example.com/oauth/token"
    sso_userinfo_url: str = "https://sso.example.com/oauth/userinfo"
    sso_client_id: str = "change-me"
    sso_client_secret: str = "change-me"
    sso_redirect_uri: str = "http://localhost:5173/auth/callback"

    # MinIO placeholders
    minio_endpoint: str = "localhost:9000"
    minio_access_key: str = "minioadmin"
    minio_secret_key: str = "minioadmin"
    minio_bucket: str = "csg-materials"


settings = Settings()

