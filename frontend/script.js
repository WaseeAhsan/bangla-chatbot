async function send() {
  const queryInput = document.getElementById("query");
  const query = queryInput.value.trim();
  const responseEl = document.getElementById("response");
  const askBtn = document.getElementById("askBtn");
  const topicValueEl = document.getElementById("topicValue");
  const difficultyValueEl = document.getElementById("difficultyValue");

  if (!query) {
    responseEl.innerText = "প্রশ্ন লিখে Ask চাপুন।";
    return;
  }

  askBtn.disabled = true;
  responseEl.innerText = "উত্তর তৈরি হচ্ছে...";
  topicValueEl.innerText = "-";
  difficultyValueEl.innerText = "-";

  try {
    const backendBase = window.BACKEND_URL || "http://127.0.0.1:8000";
    const res = await fetch(`${backendBase}/chat`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ query })
    });

    if (!res.ok) {
      throw new Error("Request failed");
    }

    const data = await res.json();
    const hasAnswer = Boolean(data.found);
    responseEl.innerText = hasAnswer
      ? data.answer
      : "দুঃখিত, আমি এই প্রশ্নের উত্তর খুঁজে পাইনি।";

    topicValueEl.innerText = data.topic || "N/A";
    difficultyValueEl.innerText = data.difficulty || "N/A";
  } catch (error) {
    responseEl.innerText = "সার্ভারের সাথে সংযোগে সমস্যা হচ্ছে।";
    topicValueEl.innerText = "N/A";
    difficultyValueEl.innerText = "N/A";
  } finally {
    askBtn.disabled = false;
  }
}

document.getElementById("query").addEventListener("keydown", function (event) {
  if (event.key === "Enter") {
    send();
  }
});