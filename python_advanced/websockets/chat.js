const status = document.querySelector("#status");
const messages = document.querySelector("#messages");
const form = document.querySelector("#message-form");
const input = document.querySelector("#message");

const socket = new WebSocket("ws://localhost:8000/ws");

function addMessage(text, type) {
  const message = document.createElement("p");
  message.className = `message ${type}`;
  message.textContent = text;
  messages.appendChild(message);
  messages.scrollTop = messages.scrollHeight;
}

socket.addEventListener("open", () => {
  status.textContent = "Connected";
  status.className = "status connected";
  input.focus();
});

socket.addEventListener("message", (event) => {
  addMessage(event.data, "received");
});

socket.addEventListener("close", () => {
  status.textContent = "Disconnected";
  status.className = "status disconnected";
});

socket.addEventListener("error", () => {
  status.textContent = "Connection error";
  status.className = "status disconnected";
});

form.addEventListener("submit", (event) => {
  event.preventDefault();

  const text = input.value;
  if (socket.readyState !== WebSocket.OPEN || text.trim() === "") {
    return;
  }

  socket.send(text);
  addMessage(text, "sent");
  input.value = "";
  input.focus();
});
