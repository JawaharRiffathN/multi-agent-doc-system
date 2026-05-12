from fastapi import APIRouter, WebSocket
import asyncio
from app.utils.progress_store import progress_data

router = APIRouter()


@router.websocket("/ws/progress")
async def websocket_progress(websocket: WebSocket):
    await websocket.accept()

    try:
        while True:
            print("WS:", progress_data)

            await websocket.send_json(progress_data)

            if progress_data["progress"] == 100:
                await asyncio.sleep(1)
                break

            await asyncio.sleep(1)

    except Exception as e:
        print("WebSocket error:", e)
