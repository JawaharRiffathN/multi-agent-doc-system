from fastapi import APIRouter, WebSocket
import asyncio

print("WEBSOCKET FILE LOADED")

router = APIRouter()

@router.websocket("/ws")
async def websocket_progress(websocket: WebSocket):
    print("CLIENT CONNECTED")
    await websocket.accept()

    await websocket.send_json({"progress": 10, "message": "Connected"})
    await asyncio.sleep(2)

    await websocket.send_json({"progress": 100, "message": "Completed"})
    await websocket.close()