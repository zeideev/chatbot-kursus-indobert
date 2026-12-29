const $ = (id) => document.getElementById(id);
const session = Math.random().toString(36).slice(2) + Date.now();
let busy = false;

function add(text, who) {
  const el = document.createElement("div");
  el.className = "msg " + who;
  el.textContent = text;
  $("log").append(el);
  $("log").scrollTop = $("log").scrollHeight;
  return el;
}

async function send(message) {
  if (!message || busy) return;
  busy = true;
  add(message, "user");
  $("input").value = "";
  const bubble = add("Sedang memproses", "bot");
  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ session_id: session, message }),
    });
    if (!res.ok) throw new Error(res.status);
    const d = await res.json();
    bubble.textContent = d.reply;
    $("normalized").textContent = d.normalized || "-";
    $("model").textContent = d.model_intent
      ? `${d.model_intent} (${(d.confidence * 100).toFixed(1)}%)` : "Tidak dipakai";
    $("intent").textContent = d.intent;
    $("source").textContent = d.source;
    $("previous").textContent = d.previous_intent || "-";
  } catch {
    bubble.textContent = "Pesan gagal diproses. Cek apakah server masih berjalan, lalu kirim lagi.";
  }
  busy = false;
}

$("form").addEventListener("submit", (e) => { e.preventDefault(); send($("input").value.trim()); });
document.querySelectorAll("#examples button").forEach((b) => (b.onclick = () => send(b.textContent)));
add("Hai! Mau tanya apa soal kursusnya?", "bot");
