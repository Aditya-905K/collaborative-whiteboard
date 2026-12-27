// Current tool settings, shared with canvas.js
const settings = { tool: "pen", color: "#1d3557", size: 4 };

document.querySelectorAll("[data-tool]").forEach((button) => {
  button.addEventListener("click", () => {
    settings.tool = button.dataset.tool;
    document.querySelectorAll("[data-tool]").forEach((b) => b.classList.toggle("active", b === button));
  });
});
document.getElementById("color").addEventListener("input", (e) => (settings.color = e.target.value));
document.getElementById("size").addEventListener("input", (e) => (settings.size = Number(e.target.value)));
