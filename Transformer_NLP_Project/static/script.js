const input = document.getElementById("textInput");
const count = document.getElementById("charCount");
const analyzeBtn = document.getElementById("analyzeBtn");
const emptyState = document.getElementById("emptyState");
const resultState = document.getElementById("resultState");
const loadingState = document.getElementById("loadingState");

function updateCount(){ count.textContent = `${input.value.length} / 5000`; }
input.addEventListener("input", updateCount);
updateCount();

document.getElementById("clearBtn").addEventListener("click", () => {
  input.value = ""; updateCount(); input.focus();
});
document.querySelectorAll("[data-example]").forEach(button => {
  button.addEventListener("click", () => { input.value = button.dataset.example; updateCount(); });
});

analyzeBtn.addEventListener("click", async () => {
  const text = input.value.trim();
  if (text.length < 2) { alert("Please enter at least 2 characters."); return; }
  analyzeBtn.disabled = true;
  emptyState.classList.add("hidden");
  resultState.classList.add("hidden");
  loadingState.classList.remove("hidden");
  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({text})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Could not analyze text.");
    const positive = data.sentiment === "Positive";
    document.getElementById("sentiment").textContent = data.sentiment;
    document.getElementById("sentiment").classList.toggle("negative", !positive);
    document.getElementById("resultIcon").textContent = positive ? "☺" : "☹";
    document.getElementById("resultIcon").classList.toggle("negative", !positive);
    document.getElementById("confidence").textContent = `${data.confidence.toFixed(2)}%`;
    document.getElementById("meterFill").style.width = `${data.confidence}%`;
    document.getElementById("analyzedText").textContent = data.text;
    loadingState.classList.add("hidden");
    resultState.classList.remove("hidden");
  } catch (error) {
    loadingState.classList.add("hidden");
    emptyState.classList.remove("hidden");
    alert(error.message);
  } finally {
    analyzeBtn.disabled = false;
  }
});
