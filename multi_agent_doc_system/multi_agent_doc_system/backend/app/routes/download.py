from fastapi import APIRouter
from fastapi.responses import FileResponse

router = APIRouter()

@router.get("/download-report")
def download_report():
    return FileResponse(
        "output/report.md",
        filename="report.md"
    )