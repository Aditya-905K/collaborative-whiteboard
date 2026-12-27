const roomInput = document.getElementById("room");
roomInput.value = new URLSearchParams(location.search).get("room") || "";

document.getElementById("join").addEventListener("submit", (e) => {
  e.preventDefault();
  const room = roomInput.value.trim().toUpperCase();
  const name = document.getElementById("name").value.trim();
  if (!name) return;
  history.replaceState(null, "", `?room=${room}`); // makes the link shareable
  connect(room, name);
});
