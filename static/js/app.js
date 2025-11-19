async function postJSON(url = '', data = {}) {
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  return res.json();
}

function appendMessage(role, text) {
  const chat = document.getElementById('chatWindow');
  if (!chat) return;
  const div = document.createElement('div');
  div.className = `msg ${role}`;
  div.textContent = text;
  chat.appendChild(div);
  chat.scrollTop = chat.scrollHeight;
}

document.addEventListener('DOMContentLoaded', () => {
  const chatForm = document.getElementById('chatForm');
  const chatInput = document.getElementById('chatInput');
  const saveBtn = document.getElementById('saveBtn');

  if (chatForm) {
    chatForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const text = chatInput.value.trim();
      if (!text) return;
      appendMessage('user', text);
      chatInput.value = '';
      try {
        const resp = await postJSON('/api/chat', { message: text });
        if (resp.reply) appendMessage('bot', resp.reply);
      } catch (e) {
        appendMessage('bot', 'Sorry, something went wrong.');
      }
    });
  }

  document.querySelectorAll('.fav-btn').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const title = btn.getAttribute('data-title');
      try {
        const resp = await postJSON('/api/favorite', { title });
        btn.textContent = 'Added ✓';
      } catch (e) {
        console.error(e);
      }
    });
  });

  document.querySelectorAll('.trivia-btn').forEach((btn, idx) => {
    btn.addEventListener('click', async () => {
      const title = btn.getAttribute('data-title');
      try {
        const res = await fetch(`/api/trivia?title=${encodeURIComponent(title)}`);
        const data = await res.json();
        const triviaContainer = document.querySelector(`#trivia-${idx+1}`) || document.getElementById('trivia-block');
        if (triviaContainer && data.trivia) {
          triviaContainer.textContent = data.trivia;
        }
      } catch (e) {
        console.error(e);
      }
    });
  });

  if (saveBtn) {
    saveBtn.addEventListener('click', async () => {
      try {
        const resp = await postJSON('/api/save', {});
        saveBtn.textContent = 'Saved ✓';
        setTimeout(() => (saveBtn.textContent = 'Save Favorites'), 1500);
      } catch (e) {
        console.error(e);
      }
    });
  }
});