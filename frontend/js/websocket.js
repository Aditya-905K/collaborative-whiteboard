let socket = null;
const clientId = Math.random().toString(36).slice(2, 12);

const isConnected = () => socket !== null && socket.readyState === WebSocket.OPEN;
const send = (message) => isConnected() && socket.send(JSON.stringify(message));
const setStatus = (text) => (document.getElementById("status").textContent = text);

function connect(room, name) {
  if (socket) { socket.onclose = null; socket.close(); }
  strokes = []; current = null; redraw();
  const scheme = location.protocol === "https:" ? "wss" : "ws";
  socket = new WebSocket(`${scheme}://${location.host}/ws/${room}?${new URLSearchParams({ name, client: clientId })}`);
  setStatus("Connecting…");

  socket.onmessage = (event) => {
    const msg = JSON.parse(event.data);
    if (msg.type === "init") strokes = msg.strokes;
    if (msg.type === "stroke") strokes.push(msg.stroke);
    if (msg.type === "remove") strokes = strokes.filter((s) => s.id !== msg.id);
    if (msg.type === "clear") strokes = [];
    if (msg.type === "users") setStatus(`Room ${room}: ${msg.users.join(", ")}`);
    redraw();
  };
  socket.onclose = () => setStatus("Disconnected. Click Join room to reconnect.");
}
