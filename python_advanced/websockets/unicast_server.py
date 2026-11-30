#!/usr/bin/env python3

"""A WebSocket server that sends each response only to its sender."""

import asyncio

import websockets


connected_clients = set()


async def connection_handler(websocket):
    """Handle messages from one connected client."""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            await websocket.send(f"U:{message}")
    finally:
        connected_clients.remove(websocket)


async def main():
    """Start the unicast server and keep it running indefinitely."""
    async with websockets.serve(connection_handler, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())

