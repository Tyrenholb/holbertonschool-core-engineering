# WebSockets Project

This project explores WebSocket communication in Python, from a basic echo
server through validation, unicast, broadcast, ASGI integration, and a browser
client.

## Requirements

- Python 3
- `websockets`
- `starlette`
- `uvicorn`

Install the dependencies in a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
pip install websockets starlette uvicorn
```

On Windows, activate the environment with `.venv\Scripts\activate`.

## Project stages

### Echo server

[`echo_server.py`](./echo_server.py) echoes every message back to the client.
It listens on `127.0.0.1:8765`.

```bash
python echo_server.py
```

### Message validation

[`validation_server.py`](./validation_server.py) rejects empty and whitespace-only
messages with `ERR:EMPTY`. Other messages receive an `OK:` prefix while
preserving the original text.

```bash
python validation_server.py
```

### Unicast

[`unicast_server.py`](./unicast_server.py) tracks connected clients and sends
each response only to the client that sent the message. Responses use the
`U:` prefix.

```bash
python unicast_server.py
```

### Broadcast

[`broadcast_server.py`](./broadcast_server.py) sends each message to every
currently connected client using the `B:` prefix.

```bash
python broadcast_server.py
```

To observe broadcasting, start the server and connect two or more clients in
separate terminals:

```bash
websockets ws://127.0.0.1:8765
```

### ASGI application

[`asgi_server.py`](./asgi_server.py) uses Starlette and provides:

- `GET /` — serves the browser client
- `GET /style.css` — serves the stylesheet
- `GET /chat.js` — serves the browser JavaScript
- WebSocket `/ws` — echoes text messages to the sender

Start it with Uvicorn:

```bash
uvicorn asgi_server:app --host 0.0.0.0 --port 8000 --reload
```

The ASGI application is available at <http://localhost:8000> and its WebSocket
endpoint is `ws://localhost:8000/ws`.

### Browser client

The browser client consists of:

- [`index.html`](./index.html) — page structure and message form
- [`chat.js`](./chat.js) — WebSocket connection and message handling
- [`style.css`](./style.css) — page styling

With the ASGI server running, open <http://localhost:8000> in a browser. Enter
a message and select **Send**. The page sends the message through the WebSocket
connection and displays the server response without reloading.

## Command-line client

[`ws_client.py`](./ws_client.py) connects to a WebSocket server, sends one
message, and prints the response:

```bash
python ws_client.py
```

The client is configured for `ws://localhost:8765`, so start one of the
standalone servers before running it.

## Notes

- Only one server should use a given port at a time.
- The standalone examples use port `8765`.
- The ASGI application uses port `8000`.
- A browser address bar sends HTTP; use the browser client or a WebSocket
  client tool to connect to a WebSocket endpoint.
