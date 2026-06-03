from __future__ import annotations

from celery import Celery

from app.config import settings


celery_app = Celery(
    "csg",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
)

# 骨架阶段仅提供配置入口，不注册实际任务
celery_app.conf.update(
    task_track_started=True,
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Shanghai",
    enable_utc=False,
)

