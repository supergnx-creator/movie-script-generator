const form = document.getElementById('generator-form');
const output = document.getElementById('output');

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  output.textContent = 'Generating screenplay...';

  const payload = {
    title: document.getElementById('title').value,
    genre: document.getElementById('genre').value,
    logline: document.getElementById('logline').value,
    tone: document.getElementById('tone').value,
    pages: Number(document.getElementById('pages').value),
  };

  try {
    const res = await fetch('/api/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Request failed');
    output.textContent = data.screenplay;
  } catch (err) {
    output.textContent = `Error: ${err.message}`;
  }
});
