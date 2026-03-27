from fastapi import FastAPI, BackgroundTasks, UploadFile, File, status
from app.api.endpoints import process, cookies
from app.core.config import settings

app = FastAPI(title="ReelRecall API", version="1.0.0")

# Include Routers
app.include_router(process.router, prefix="/api/v1", tags=["processing"])
app.include_router(cookies.router, prefix="/api/v1", tags=["cookies"])

@app.get("/")
async def root():
    return {"message": "ReelRecall API is online"}
