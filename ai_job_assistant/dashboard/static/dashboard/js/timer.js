let seconds = 3600;

function startTimer() {
  const timerDisplay = document.getElementById("timerDisplay");
  const interval = setInterval(() => {
    let mins = Math.floor(seconds / 60);
    let secs = seconds % 60;
    if (timerDisplay) timerDisplay.textContent = `Time Left: ${mins}m ${secs}s`;
    if (seconds <= 0) {
      clearInterval(interval);
      if (timerDisplay) timerDisplay.textContent = "Session complete!";
    }
    seconds--;
  }, 1000);
}
