from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.config import settings
import os
import aiofiles

router = APIRouter()

@router.post("/upload-cookies")
async def upload_cookies(file: UploadFile = File(...)):
    """
    Endpoint to manually refresh the Instagram cookies file.
    """
    if not file.filename.endswith(".txt"):
        raise HTTPException(status_code=400, detail="Only .txt files are allowed")
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(settings.COOKIE_PATH), exist_ok=True)
    
    async with aiofiles.open(settings.COOKIE_PATH, "wb") as out_file:
        content = await file.read()
        await out_file.write(content)
        
    return {"message": f"Cookies updated at {settings.COOKIE_PATH}"}
