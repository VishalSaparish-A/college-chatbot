const chatBox = document.getElementById("chat-box");
const input = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const suggestionsDiv = document.getElementById("suggestions");

// Show a message in the chat window
function addMessage(text, sender) {
  const div = document.createElement("div");
  div.className = "message " + sender;
  div.textContent = text;
  chatBox.appendChild(div);
  chatBox.scrollTop = chatBox.scrollHeight;
}

// Send the question to the server and show the reply
async function sendMessage(text) {
  text = text.trim();
  if (!text) return;

  addMessage(text, "user");
  input.value = "";

  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text })
    });
    const data = await response.json();
    addMessage(data.reply, "bot");
  } catch (error) {
    addMessage("Sorry, something went wrong. Please try again.", "bot");
  }
}

// Load the predefined question buttons
async function loadSuggestions() {
  const response = await fetch("/suggestions");
  const questions = await response.json();
  questions.forEach(q => {
    const chip = document.createElement("button");
    chip.className = "chip";
    chip.textContent = q;
    chip.onclick = () => sendMessage(q);
    suggestionsDiv.appendChild(chip);
  });
}

sendBtn.onclick = () => sendMessage(input.value);
input.addEventListener("keypress", e => { if (e.key === "Enter") sendMessage(input.value); });

addMessage("Hello! 👋 I'm the college enquiry assistant. Ask me anything about admissions, or tap a question below.", "bot");
loadSuggestions();
