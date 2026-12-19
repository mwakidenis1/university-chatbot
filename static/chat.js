const form = document.getElementById("form");
const input = document.getElementById("message");
const chat = document.getElementById("chat");
const send = document.getElementById("send");
const followups = document.getElementById("followups");
const clear = document.getElementById("clear");
const promptOptions = document.getElementById("prompt-options");
const inputHint = document.getElementById("input-hint");
const conversation = [];
const defaultPrompts = [
  "BSc programmes",
  "Master's programmes",
  "TVET diplomas",
  "Next intake",
  "Fees for BSc Computer Science"
];
const shorthand = {
  comp: "computer",
  prog: "programmes",
  fee: "fees",
  feez: "fees"
};
function addBubble(text, kind, metadata) {
  const bubble = document.createElement("div");
  bubble.className = `bubble ${kind}`;
  bubble.textContent = text;
  if (metadata) {
    const meta = document.createElement("span");
    meta.className = "intent-meta";
    meta.textContent = `Intent: ${metadata.intent.replace(/_/g, " ")} | confidence ${Math.round(metadata.confidence * 100)}%`;
    bubble.appendChild(meta);
  }
  chat.appendChild(bubble);
  chat.scrollTop = chat.scrollHeight;
}

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

const TYPE_CHUNK = 6;
const TYPE_INTERVAL = 45;
const PAUSE_CHARS = ".!?";
const PAUSE_EXTRA = 300;

async function typeBubble(text, kind, metadata) {
  const bubble = document.createElement("div");
  bubble.className = `bubble ${kind}`;
  bubble.textContent = "";
  chat.appendChild(bubble);
  chat.scrollTop = chat.scrollHeight;

  let i = 0;
  while (i < text.length) {
    const end = Math.min(i + TYPE_CHUNK, text.length);
    bubble.textContent = text.slice(0, end);
    chat.scrollTop = chat.scrollHeight;
    i = end;
    await sleep(TYPE_INTERVAL);
    if (i < text.length && PAUSE_CHARS.includes(text[i - 1])) {
      await sleep(PAUSE_EXTRA);
    }
  }

  if (metadata) {
    const meta = document.createElement("span");
    meta.className = "intent-meta";
    meta.textContent = `Intent: ${metadata.intent.replace(/_/g, " ")} | confidence ${Math.round(metadata.confidence * 100)}%`;
    bubble.appendChild(meta);
  }
  return bubble;
}

function remember(role, content) {
  conversation.push({ role, content: content.slice(0, 300) });
  while (conversation.length > 8) conversation.shift();
}

function updatePromptOptions(suggestions) {
  const recentSuggestions = Array.isArray(suggestions) ? suggestions.slice(0, 4) : [];
  promptOptions.replaceChildren();
  [...new Set([...recentSuggestions, ...defaultPrompts])].forEach((prompt) => {
    const option = document.createElement("option");
    option.value = prompt;
    promptOptions.appendChild(option);
  });
}

function updateInputHint() {
  const firstWord = input.value.trim().toLowerCase().split(/\s+/, 1)[0];
  inputHint.textContent = shorthand[firstWord]
    ? `I'll understand "${firstWord}" as "${shorthand[firstWord]}".`
    : "";
}

function showFollowups(suggestions) {
  followups.replaceChildren();
  (suggestions || []).slice(0, 4).forEach((text) => {
    const button = document.createElement("button");
    button.className = "suggestion";
    button.type = "button";
    button.textContent = text;
    button.addEventListener("click", () => sendMessage(text));
    followups.appendChild(button);
  });
  followups.hidden = followups.childElementCount === 0;
}

function addTypingIndicator() {
  const bubble = document.createElement("div");
  bubble.className = "bubble bot typing";
  bubble.id = "typing";
  bubble.setAttribute("aria-label", "Searching the MUST prospectus");
  bubble.innerHTML = 'Searching the prospectus <span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>';
  chat.appendChild(bubble);
  chat.scrollTop = chat.scrollHeight;
  return bubble;
}

async function sendMessage(text) {
  const message = text.trim();
  if (!message || send.disabled) return;
  addBubble(message, "user");
  const context = conversation.slice(-8);
  remember("user", message);
  input.value = "";
  updateInputHint();
  send.disabled = true;
  const typing = addTypingIndicator();
  try {
    const response = await fetch("/message", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message, context })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.response || "The request could not be completed.");
    if (typeof data.response !== "string" || typeof data.intent !== "string") {
      throw new Error("The chatbot returned an invalid response.");
    }
    typing.remove();
    const reply = [data.response];
    if (data.corrected) reply.push(`I understood that as: ${data.corrected}.`);
    if (data.clarity) reply.push(data.clarity);
    const renderedReply = reply.join("\n\n");
    const metadata = Number.isFinite(data.confidence)
      ? { intent: data.intent, confidence: data.confidence }
      : null;
    await typeBubble(renderedReply, "bot", metadata);
    remember("assistant", renderedReply);
    showFollowups(data.suggestions);
    updatePromptOptions(data.suggestions);
  } catch (error) {
    typing.remove();
    addBubble(error.message || "Could not reach the chatbot. Please try again.", "bot");
  } finally {
    send.disabled = false;
    input.focus();
  }
}

function handleManualSubmit(event) {
  event.preventDefault();
  sendMessage(input.value);
}

clear.addEventListener("click", () => {
  conversation.length = 0;
  chat.replaceChildren();
  followups.replaceChildren();
  followups.hidden = true;
  updatePromptOptions([]);
  addBubble("Chat cleared. Ask me about a MUST programme, fee, intake, or campus.", "bot");
  input.focus();
});

form.addEventListener("submit", handleManualSubmit);

input.addEventListener("input", updateInputHint);
document.querySelectorAll(".suggestions .suggestion").forEach((button) => {
  button.addEventListener("click", () => sendMessage(button.textContent));
});

updatePromptOptions([]);
updateInputHint();
