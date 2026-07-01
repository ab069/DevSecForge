import json
import asyncio
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import set as SetType

router = APIRouter()

active_connections: SetType[WebSocket] = set()


async def broadcast_event(event_type: str, data: dict):
    message = json.dumps({"type": event_type, "data": data})
    dead = set()
    for ws in active_connections:
        try:
            await ws.send_text(message)
        except Exception:
            dead.add(ws)
    active_connections.difference_update(dead)


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    active_connections.add(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            msg = json.loads(data)
            if msg.get("type") == "ping":
                await websocket.send_text(json.dumps({"type": "pong"}))
    except WebSocketDisconnect:
        active_connections.discard(websocket)
    except Exception:
        active_connections.discard(websocket)
