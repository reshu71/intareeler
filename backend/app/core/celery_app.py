from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "reel_recall_tasks",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_remote_tracebacks=True,
)

celery_app.conf.task_routes = {
    "app.tasks.reel_tasks.*": {"queue": "reel_queue"}
}
