const canvas = document.getElementById("board");
const ctx = canvas.getContext("2d");
let strokes = [];   // everything on the board
let current = null; // stroke being drawn right now

// The canvas is scaled by CSS, so convert screen pixels to canvas pixels
function point(e) {
  const box = canvas.getBoundingClientRect();
  const x = ((e.clientX - box.left - canvas.clientLeft) * canvas.width) / canvas.clientWidth;
  const y = ((e.clientY - box.top - canvas.clientTop) * canvas.height) / canvas.clientHeight;
  const clamp = (v, max) => Math.round(Math.min(Math.max(v, 0), max));
  return [clamp(x, canvas.width), clamp(y, canvas.height)];
}

function drawStroke({ tool, color, size, points }) {
  const [x0, y0] = points[0];
  const [x1, y1] = points[points.length - 1];
  ctx.strokeStyle = tool === "eraser" ? "#ffffff" : color;
  ctx.lineWidth = size;
  ctx.lineCap = ctx.lineJoin = "round";
  ctx.beginPath();
  if (tool === "rect") {
    ctx.rect(x0, y0, x1 - x0, y1 - y0);
  } else {
    ctx.moveTo(x0, y0);
    const rest = tool === "line" ? [[x1, y1]] : points;
    rest.forEach(([x, y]) => ctx.lineTo(x, y));
  }
  ctx.stroke();
}

function redraw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  strokes.forEach(drawStroke);
  if (current) drawStroke(current);
}

canvas.addEventListener("pointerdown", (e) => {
  if (!isConnected() || e.button !== 0) return;
  canvas.setPointerCapture(e.pointerId);
  const id = Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
  current = { id, ...settings, points: [point(e)] };
  redraw();
});

canvas.addEventListener("pointermove", (e) => {
  if (!current) return;
  if (current.points.length < 5000) current.points.push(point(e));
  redraw();
});

function finishStroke() {
  if (!current) return;
  strokes.push(current);
  send({ type: "stroke", stroke: current });
  current = null;
  redraw();
}
canvas.addEventListener("pointerup", finishStroke);
canvas.addEventListener("pointercancel", finishStroke);

document.getElementById("undo").addEventListener("click", () => send({ type: "undo" }));
document.getElementById("clear").addEventListener("click", () => send({ type: "clear" }));
