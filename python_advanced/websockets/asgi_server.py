#!/usr/bin/env python3

"""Starlette ASGI application with HTTP and WebSocket endpoints."""

from pathlib import Path

from starlette.applications import Starlette
from starlette.responses import FileResponse
from starlette.routing import Route, WebSocketRoute
from starlette.websockets import WebSocket, WebSocketDisconnect


BASE_DIR = Path(__file__).parent


async def homepage(request):
    """Serve the WebSocket echo page."""
    return FileResponse(BASE_DIR / "index.html")


async def stylesheet(request):
    """Serve the browser client stylesheet."""
    return FileResponse(BASE_DIR / "style.css")


async def javascript(request):
    """Serve the browser client JavaScript."""
    return FileResponse(BASE_DIR / "chat.js")


async def websocket_endpoint(websocket: WebSocket):
    """Echo text messages received on the /ws endpoint."""
    await websocket.accept()
    try:
        while True:
            message = await websocket.receive_text()
            await websocket.send_text(message)
    except WebSocketDisconnect:
        pass


app = Starlette(
    routes=[
        Route("/", homepage),
        Route("/style.css", stylesheet),
        Route("/chat.js", javascript),
        WebSocketRoute("/ws", websocket_endpoint),
    ]
)
