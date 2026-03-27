from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.tasks.reel_tasks import process_reel_task
import uuid

router = APIRouter()

class ProcessRequest(BaseModel):
    url: str
    user_id: str

@router.post("/process-reel")
async def process_reel(request: ProcessRequest):
    job_id = str(uuid.uuid4())
    # Delay a Celery task
    process_reel_task.apply_async(
        args=[request.url, request.user_id, job_id],
        task_id=job_id,
        queue="reel_queue"
    )
    return {"job_id": job_id, "status": "queued"}

@router.get("/status/{job_id}")
async def get_status(job_id: str):
    from app.core.celery_app import celery_app
    res = celery_app.AsyncResult(job_id)
    return {"job_id": job_id, "status": res.status, "result": res.result if res.ready() else None}
