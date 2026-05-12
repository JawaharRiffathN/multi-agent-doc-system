from fastapi import FastAPI, UploadFile, File, HTTPException
import shutil
import os
import zipfile

from pydantic import BaseModel
from app.agents.orchestrator import run_pipeline
from app.websocket.progress import router as ws_router
from app.routes.agents import router as agents_router
from app.routes.download import router as download_router
from app.routes.upload import router as upload_router
from fastapi.staticfiles import StaticFiles

app = FastAPI()

class AnalyzeRequest(BaseModel):
     path:str

# register websocket
app.include_router(ws_router)
app.include_router(agents_router)
app.include_router(download_router)
app.include_router(upload_router)

app.mount("/", StaticFiles(directory="app/frontend", html=True), name="frontend")




UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# -------------------
# HEALTH CHECK
# -------------------
@app.get("/")
def home():
    return {"message": "System Running"}


@app.post("/analyze")
def analyze(request:AnalyzeRequest):
    return run_pipeline(request.path)




# -------------------
# UPLOAD ZIP
# -------------------
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    if not file.filename.endswith(".zip"):
        raise HTTPException(status_code=400, detail="Only ZIP files allowed")

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "File uploaded successfully",
        "file_path": file_path
    }


# -------------------
# ANALYZE (FINAL CLEAN)
# -------------------
class AnalyzeRequest(BaseModel):
    path: str


@app.post("/analyze")
def analyze(request: AnalyzeRequest):

    path = request.path # ✔ correct

    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="Path not found")

    extracted_path = path

    if path.endswith(".zip"):
        extracted_path = path.replace(".zip", "")

        with zipfile.ZipFile(path, 'r') as zip_ref:
            zip_ref.extractall(extracted_path)

        path = extracted_path

    return run_pipeline(path)
