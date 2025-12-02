const chatBox = document.getElementById("chatMessages");

function addMessage(msg) {
  if (!chatBox) return;
  const p = document.createElement("p");
  p.textContent = msg;
  chatBox.appendChild(p);
  chatBox.scrollTop = chatBox.scrollHeight;
}

document.getElementById("startRun")?.addEventListener("click", async () => {
  const res = await fetch("/start_run/");
  const data = await res.json();
  addMessage("Started session: " + data.session_id);
  startTimer();
});

document.getElementById("pauseRun")?.addEventListener("click", async () => {
  await fetch("/pause_run/");
  addMessage("Run paused.");
});

document.getElementById("showApplied")?.addEventListener("click", async () => {
  const res = await fetch("/show_applied/");
  const data = await res.json();
  addMessage("Applied jobs: " + JSON.stringify(data.applied_jobs));
});
