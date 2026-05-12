import os
import zipfile

from fastapi import APIRouter, UploadFile, File, Depends, Form, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.project import Project

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/upload")
def upload_project(
    user_id: int = Form(...),
    file: UploadFile = File(None),
    folder_path: str = Form(None),
    db: Session = Depends(get_db)
):

    # =========================
    # CASE 1: Folder input
    # =========================
    if folder_path:
        extract_path = folder_path
        project_name = os.path.basename(folder_path)

    # =========================
    # CASE 2: ZIP upload
    # =========================
    elif file and file.filename.endswith(".zip"):

        file_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_path, "wb") as buffer:
            buffer.write(file.file.read())

        extract_path = file_path.replace(".zip", "")

        with zipfile.ZipFile(file_path, 'r') as zip_ref:
            zip_ref.extractall(extract_path)

        project_name = file.filename

    else:
        raise HTTPException(
            status_code=400,
            detail="Provide either ZIP file or folder path"
        )

    # =========================
    # Save in DB
    # =========================
    project = Project(
        user_id=user_id,
        project_name=project_name,
        file_path=extract_path,
        status="uploaded"
    )

    db.add(project)
    db.commit()
    db.refresh(project)

    return {
        "message": "Project uploaded successfully",
        "project_id": project.id,
        "extracted_path": extract_path
    }

