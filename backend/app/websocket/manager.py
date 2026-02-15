"""WebSocket connection manager: track connections, broadcast, online status."""

import json
from typing import Dict, Set

from fastapi import WebSocket


class ConnectionManager:
    """In-memory connection manager. For horizontal scaling use Redis pub/sub."""

    def __init__(self):
        # user_id -> set of WebSocket
        self._connections: Dict[str, Set[WebSocket]] = {}
        # ws -> user_id (for cleanup)
        self._ws_to_user: Dict[WebSocket, str] = {}

    async def connect(self, websocket: WebSocket, user_id: str) -> None:
        await websocket.accept()
        if user_id not in self._connections:
            self._connections[user_id] = set()
        self._connections[user_id].add(websocket)
        self._ws_to_user[websocket] = user_id

    def disconnect(self, websocket: WebSocket) -> None:
        user_id = self._ws_to_user.pop(websocket, None)
        if user_id and user_id in self._connections:
            self._connections[user_id].discard(websocket)
            if not self._connections[user_id]:
                del self._connections[user_id]

    def is_online(self, user_id: str) -> bool:
        return user_id in self._connections and len(self._connections[user_id]) > 0

    async def send_to_user(self, user_id: str, event: str, payload: dict) -> None:
        if user_id not in self._connections:
            return
        msg = json.dumps({"event": event, "payload": payload})
        dead = set()
        for ws in self._connections[user_id]:
            try:
                await ws.send_text(msg)
            except Exception:
                dead.add(ws)
        for ws in dead:
            self.disconnect(ws)

    async def broadcast_online_status(self, user_id: str, online: bool) -> None:
        """Notify others that user came online/offline. Could broadcast to all or to conversation partners."""
        # Simplified: could iterate over all connections and send "user:online" with {user_id, online}
        pass


ws_manager = ConnectionManager()
