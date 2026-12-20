const form = document.getElementById("form");
const input = document.getElementById("message");
const chat = document.getElementById("chat");
const send = document.getElementById("send");
const followups = document.getElementById("followups");
const clear = document.getElementById("clear");
const promptOptions = document.getElementById("prompt-options");
const inputHint = document.getElementById("input-hint");
const attachmentsEl = document.getElementById("attachments");
const attachInput = document.getElementById("attachments-input");
const attachBtn = document.getElementById("attach");
const micBtn = document.getElementById("mic");
const ttsBtn = document.getElementById("tts");
const voiceStatus = document.getElementById("voice-status");
const voiceWave = document.getElementById("voice-wave");
const voiceBar = document.getElementById("voice-bar");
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
let pendingFiles = [];
let mediaRecorder = null;
let audioChunks = [];
let isRecording = false;
let ttsAudio = null;
let ttsCancelled = false;
let animationId = null;
let waveformCtx = null;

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
  if (!followups) return;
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

function mimeCategory(mime) {
  if (/^audio\//.test(mime)) return "audio";
  if (/^image\//.test(mime)) return "image";
  if (mime === "application/pdf") return "pdf";
  if (mime === "text/plain") return "text";
  return "file";
}

function humanSize(bytes) {
  if (bytes < 1024) return bytes + " B";
  if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + " KB";
  return (bytes / (1024 * 1024)).toFixed(2) + " MB";
}

function addAttachmentPreview(file) {
  const item = document.createElement("div");
  item.className = "attachment pending";
  item.dataset.name = file.name;
  const cat = mimeCategory(file.type);
  let preview = "";
  if (cat === "image") {
    preview = `<img class="attachment-thumb" src="${URL.createObjectURL(file)}" alt="${file.name}">`;
  } else if (cat === "audio") {
    preview = `<audio class="attachment-thumb" controls src="${URL.createObjectURL(file)}"></audio>`;
  } else if (cat === "pdf") {
    preview = `<div class="attachment-thumb pdf-icon">PDF</div>`;
  } else {
    preview = `<div class="attachment-thumb doc-icon">${cat.toUpperCase()}</div>`;
  }
  item.innerHTML = `
    ${preview}
    <div class="attachment-info">
      <div class="attachment-name" title="${file.name}">${file.name}</div>
      <div class="attachment-meta">${humanSize(file.size)} • ${file.type}</div>
    </div>
    <button class="attachment-remove" type="button" aria-label="Remove ${file.name}">&times;</button>
  `;
  item.querySelector(".attachment-remove").addEventListener("click", () => {
    pendingFiles = pendingFiles.filter((f) => f.name !== file.name && f.size !== file.size);
    item.remove();
    updateAttachUI();
  });
  attachmentsEl.appendChild(item);
  updateAttachUI();
}

function updateAttachUI() {
  attachBtn.disabled = pendingFiles.length === 0;
  attachmentsEl.hidden = pendingFiles.length === 0;
}

function clearAttachments() {
  pendingFiles = [];
  attachmentsEl.replaceChildren();
  if (attachInput) attachInput.value = "";
  updateAttachUI();
}

function renderAttachmentPart(part) {
  const wrap = document.createElement("div");
  wrap.className = `attachment rendered ${mimeCategory(part.mime)}`;
  const cat = mimeCategory(part.mime);
  let media = "";
  const url = part.url || `/files/${part.key}`;
  if (cat === "image") media = `<img class="attachment-thumb" src="${url}" alt="${part.filename}">`;
  else if (cat === "audio") media = `<audio class="attachment-thumb" controls src="${url}"></audio>`;
  else if (cat === "pdf") media = `<div class="attachment-thumb pdf-icon">PDF</div>`;
  else media = `<div class="attachment-thumb doc-icon">${cat.toUpperCase()}</div>`;
  wrap.innerHTML = `
    ${media}
    <div class="attachment-info">
      <div class="attachment-name" title="${part.filename}">${part.filename}</div>
      <div class="attachment-meta">${humanSize(part.size)} • ${part.mime}</div>
      ${part.duration_ms ? `<div class="attachment-meta">duration ${part.duration_ms}ms</div>` : ""}
      ${part.transcript ? `<div class="attachment-meta">transcript: ${part.transcript}</div>` : ""}
    </div>
  `;
  chat.appendChild(wrap);
  chat.scrollTop = chat.scrollHeight;
  return wrap;
}

function renderWidgets(widgets) {
  if (!widgets || !widgets.length) return;
  const row = document.createElement("div");
  row.className = "widget-row";
  widgets.forEach((w) => {
    let inner = "";
    if (w.kind === "datepicker") {
      inner = `<label class="widget-label">${w.label}</label><input type="date" class="widget-input" name="${w.name}" placeholder="${w.placeholder}">`;
    } else if (w.kind === "form") {
      inner = `<fieldset class="widget-form"><legend>${w.label}</legend>`;
      (w.fields || []).forEach((f) => {
        if (f.type === "select") {
          inner += `<label class="widget-label">${f.label}</label><select class="widget-input" name="${f.name}"><option value="">Select</option>${(f.options || []).map((o) => `<option value="${o}">${o}</option>`).join("")}</select>`;
        } else {
          inner += `<label class="widget-label">${f.label}</label><input type="${f.type}" class="widget-input" name="${f.name}" placeholder="${f.label}">`;
        }
      });
      inner += `<button class="widget-submit" type="button">Submit</button></fieldset>`;
    } else if (w.kind === "minichat") {
      inner = `<div class="widget-minichat"><div class="widget-label">${w.label}</div>${(w.options || []).map((o) => `<button class="widget-chip" type="button">${o}</button>`).join("")}</div>`;
    }
    const col = document.createElement("div");
    col.className = `widget widget-${w.kind}`;
    col.innerHTML = inner;
    row.appendChild(col);
  });
  chat.appendChild(row);
  chat.scrollTop = chat.scrollHeight;

  row.querySelectorAll(".widget-chip").forEach((btn) => {
    btn.addEventListener("click", () => sendMessage(btn.textContent));
  });
  row.querySelectorAll(".widget-submit").forEach((btn) => {
    btn.addEventListener("click", () => {
      const data = {};
      row.querySelectorAll(".widget-input").forEach((el) => { data[el.name] = el.value; });
      sendMessage(JSON.stringify({ widget: widgets.find((w) => w.name === row.querySelector('.widget-submit')?.closest('.widget')?.querySelector('.widget-input')?.name || 'unknown'), values: data }));
    });
  });
}

function initWaveform() {
  const canvas = voiceWave;
  if (!canvas) return;
  waveformCtx = canvas.getContext("2d");
  canvas.width = canvas.offsetWidth || 120;
  canvas.height = canvas.offsetHeight || 32;
}

function drawWaveform(volume) {
  if (!waveformCtx) return;
  const c = voiceWave;
  waveformCtx.clearRect(0, 0, c.width, c.height);
  waveformCtx.fillStyle = "#246c53";
  const bars = 20;
  const w = c.width / bars;
  for (let i = 0; i < bars; i++) {
    const h = Math.max(2, volume * 60 + Math.random() * 8);
    waveformCtx.fillRect(i * w + 2, (c.height - h) / 2, w - 4, h);
  }
}

function stopWaveform() {
  if (animationId) cancelAnimationFrame(animationId);
  animationId = null;
  if (waveformCtx && voiceWave) {
    waveformCtx.clearRect(0, 0, voiceWave.width, voiceWave.height);
  }
}

function animateWaveform() {
  let frame = 0;
  function loop() {
    if (!isRecording) { stopWaveform(); return; }
    const vol = 0.3 + 0.5 * Math.abs(Math.sin(frame / 5));
    drawWaveform(vol);
    frame++;
    animationId = requestAnimationFrame(loop);
  }
  loop();
}

async function toggleRecording() {
  if (isRecording) {
    isRecording = false;
    micBtn.classList.remove("recording");
    voiceStatus.textContent = "Processing…";
    try {
      mediaRecorder.stop();
      mediaRecorder.stream.getTracks().forEach((t) => t.stop());
    } catch (e) { /* ignore */ }
    await sleep(300);
    const blob = new Blob(audioChunks, { type: "audio/webm" });
    audioChunks = [];
    await handleVoiceFile(blob);
    voiceStatus.textContent = "";
    return;
  }

  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    mediaRecorder = new MediaRecorder(stream, { mimeType: "audio/webm" });
    audioChunks = [];
    mediaRecorder.ondataavailable = (e) => { if (e.data.size) audioChunks.push(e.data); };
    mediaRecorder.start(200);
    isRecording = true;
    micBtn.classList.add("recording");
    voiceStatus.textContent = "Listening…";
    initWaveform();
    animateWaveform();
  } catch (err) {
    voiceStatus.textContent = "Microphone unavailable. Type instead.";
    console.error(err);
  }
}

async function handleVoiceFile(blob) {
  const fd = new FormData();
  fd.append("audio", blob, "recording.webm");
  try {
    const res = await fetch("/stt", { method: "POST", body: fd });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "STT failed");
    if (data.transcript && data.transcript.trim()) {
      input.value = data.transcript;
      updateInputHint();
      voiceStatus.textContent = "Dictated. Press Send.";
    } else {
      voiceStatus.textContent = "No speech detected. Type instead.";
    }
  } catch (err) {
    voiceStatus.textContent = "Voice unavailable. Type instead.";
    console.error(err);
  } finally {
    stopWaveform();
  }
}

function speakText(text) {
  stopTTS();
  ttsCancelled = false;
  const url = `/files/${ttsKey}`;
  ttsAudio = new Audio(url);
  ttsAudio.play().catch(() => {});
  voiceStatus.textContent = "Speaking…";
  ttsBtn.classList.add("speaking");
  ttsAudio.onended = () => {
    ttsBtn.classList.remove("speaking");
    voiceStatus.textContent = "";
    ttsAudio = null;
  };
}

let ttsKey = null;

function stopTTS() {
  ttsCancelled = true;
  if (ttsAudio) {
    try { ttsAudio.pause(); ttsAudio.src = ""; } catch (e) {}
    ttsAudio = null;
  }
  ttsBtn.classList.remove("speaking");
  voiceStatus.textContent = "";
}

async function sendMessage(text) {
  const message = text.trim();
  if (!message && pendingFiles.length === 0) return;
  if (send.disabled && pendingFiles.length === 0) return;

  stopTTS();

  if (message) {
    addBubble(message, "user");
    remember("user", message);
    input.value = "";
    updateInputHint();
  }

  pendingFiles.forEach((f) => addAttachmentPreview(f));

  const context = conversation.slice(-8);
  send.disabled = true;
  micBtn.disabled = true;
  const typing = addTypingIndicator();
  try {
    const fd = new FormData();
    fd.append("message", message);
    fd.append("context", JSON.stringify(context));
    pendingFiles.forEach((f) => fd.append("files", f.file, f.name));
    const response = await fetch("/message", { method: "POST", body: fd });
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
    if (data.parts) data.parts.forEach(renderAttachmentPart);
    renderWidgets(data.widgets);
    remember("assistant", renderedReply);
    showFollowups(data.suggestions);
    updatePromptOptions(data.suggestions);
    clearAttachments();
    if (data.tts_key) {
      ttsKey = data.tts_key;
      if (!ttsBtn.classList.contains("muted")) speakText(renderedReply);
    }
  } catch (error) {
    typing.remove();
    addBubble(error.message || "Could not reach the chatbot. Please try again.", "bot");
  } finally {
    send.disabled = false;
    micBtn.disabled = false;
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
  if (followups) {
    followups.replaceChildren();
    followups.hidden = true;
  }
  updatePromptOptions([]);
  clearAttachments();
  stopTTS();
  addBubble("Chat cleared. Ask me about a MUST programme, fee, intake, or campus.", "bot");
  input.focus();
});

send.addEventListener("click", () => sendMessage(input.value));

form.addEventListener("submit", handleManualSubmit);

input.addEventListener("input", updateInputHint);
document.querySelectorAll(".suggestions .suggestion").forEach((button) => {
  button.addEventListener("click", () => sendMessage(button.textContent));
});

micBtn.addEventListener("click", toggleRecording);
ttsBtn.addEventListener("click", () => {
  ttsBtn.classList.toggle("muted");
  if (ttsBtn.classList.contains("muted")) {
    stopTTS();
    voiceStatus.textContent = "TTS muted";
  } else {
    voiceStatus.textContent = "";
  }
});

attachBtn.addEventListener("click", () => {
  if (attachInput) attachInput.click();
});
if (attachInput) {
  attachInput.addEventListener("change", () => {
    Array.from(attachInput.files || []).forEach((f) => {
      pendingFiles.push({ file: f, name: f.name, size: f.size, type: f.type });
      addAttachmentPreview(f);
    });
    attachInput.value = "";
  });
}

updatePromptOptions([]);
updateInputHint();
