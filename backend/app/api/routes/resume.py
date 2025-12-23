from fastapi import APIRouter, UploadFile, File
import shutil
import uuid
from backend.app.services.resume_parser import parse_resume, save_resume

router = APIRouter()

@router.post("/upload_resume")
async def upload_resume(file:UploadFile = File(...)):
    file_path = f"data/resume/{uuid.uuid4()}.pdf"

    with open(file_path, 'wb')as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    skills = parse_resume(file_path)
    save_resume(
        filename=file.filename,
        skills=skills
    )
    
    return {
        "message":"Resume processed successfully",
        "data" : skills
    }
    
