
const elMessages = document.getElementById("messages");
const elForm = document.getElementById("chat-form");
const elInput = document.getElementById("user-input");

function addBubble(text, who = "bot") {
  const div = document.createElement("div");
  div.className = `bubble ${who}`;
  div.textContent = text;
  elMessages.appendChild(div);
  elMessages.scrollTop = elMessages.scrollHeight;
}

async function sendToServer(message) {
  const res = await fetch("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message })
  });
  if (!res.ok) throw new Error("Network error");
  const data = await res.json();
  return data.reply;
}

elForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = (elInput.value || "").trim();
  if (!text) return;

  addBubble(text, "me");
  elInput.value = "";
  const thinking = "Thinking…";
  addBubble(thinking, "bot");
  const loaderIndex = elMessages.children.length - 1;

  try {
    const reply = await sendToServer(text);
    elMessages.children[loaderIndex].textContent = reply;
  } catch (err) {
    elMessages.children[loaderIndex].textContent = "Oops! Something went wrong. Try again.";
    console.error(err);
  }
});

// Warm welcome
addBubble("Hi! I'm your Flask chatbot. Ask me about time, date, or add Q&A in data/kb.json.");
