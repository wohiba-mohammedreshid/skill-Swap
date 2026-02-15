"""WebSocket endpoint: real-time messaging, online status."""

import json
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, Query

from app.websocket.manager import ws_manager
from app.core.jwt import decode_token

router = APIRouter(tags=["websocket"])


async def get_ws_user_id(
    token: str = Query(..., alias="token"),
) -> str | None:
    payload = decode_token(token)
    if not payload or payload.get("type") != "access":
        return None
    return str(payload.get("sub", ""))


@router.websocket("/ws")
async def websocket_endpoint(
    websocket: WebSocket,
    token: str = Query(..., alias="token"),
):
    user_id = await get_ws_user_id(token)
    if not user_id:
        await websocket.close(code=4001)
        return
    await ws_manager.connect(websocket, user_id)
    try:
        while True:
            data = await websocket.receive_text()
            msg = json.loads(data)
            event = msg.get("event")
            payload = msg.get("payload", {})
            if event == "message:send":
                # receiver_id, content
                receiver_id = payload.get("receiver_id")
                content = payload.get("content")
                if receiver_id and content:
                    await ws_manager.send_to_user(
                        receiver_id,
                        "message:receive",
                        {"sender_id": user_id, "content": content},
                    )
            elif event == "user:online":
                await ws_manager.send_to_user(
                    user_id,
                    "user:online",
                    {"user_id": user_id, "online": True},
                )
    except WebSocketDisconnect:
        ws_manager.disconnect(websocket)
    except Exception:
        ws_manager.disconnect(websocket)
