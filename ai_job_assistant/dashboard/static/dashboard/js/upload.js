document.getElementById("resumeForm")?.addEventListener("submit", async (e) => {
  e.preventDefault();
  let formData = new FormData(e.target);
  try {
    const response = await fetch("/upload/", { method: "POST", body: formData });
    const data = await response.json();
    document.getElementById("resumePreview").innerText = JSON.stringify(data.parsed, null, 2);
  } catch (err) {
    alert("Upload failed.");
  }
});
