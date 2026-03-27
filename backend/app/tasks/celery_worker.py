from app.core.celery_app import celery_app
# Import tasks to ensure they are registered
import app.tasks.reel_tasks
