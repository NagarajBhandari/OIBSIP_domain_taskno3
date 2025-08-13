// script.js
async function generate() {
  const payload = {
    length: parseInt(document.getElementById('length').value, 10),
    count: parseInt(document.getElementById('count').value, 10),
    use_lower: document.getElementById('lower').checked,
    use_upper: document.getElementById('upper').checked,
    use_digits: document.getElementById('digits').checked,
    use_symbols: document.getElementById('symbols').checked,
    exclude_chars: document.getElementById('exclude').value || "",
    avoid_ambiguous: document.getElementById('avoid_ambiguous').checked,
    ensure_each_selected_type: document.getElementById('ensure_each').checked
  };
  const errEl = document.getElementById('error');
  errEl.style.display = 'none';
  try {
    const resp = await fetch('/generate', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(payload)
    });
    const data = await resp.json();
    if (!data.success) {
      errEl.textContent = data.error || 'Unknown error';
      errEl.style.display = 'block';
      return;
    }
    const results = document.getElementById('results');
    results.innerHTML = '';
    data.passwords.forEach(item => {
      const div = document.createElement('div');
      div.className = 'pw';
      const left = document.createElement('div');
      left.textContent = item.pw;
      const right = document.createElement('div');
      right.innerHTML = `<span class="meta">${item.strength}</span> <button class="btn-copy" data-pw="${item.pw}">Copy</button>`;
      div.appendChild(left);
      div.appendChild(right);
      results.appendChild(div);
    });

    // Attach copy handlers
    document.querySelectorAll('.btn-copy').forEach(btn => {
      btn.addEventListener('click', async (e) => {
        const pw = e.currentTarget.getAttribute('data-pw');
        try {
          await navigator.clipboard.writeText(pw);
          e.currentTarget.textContent = 'Copied';
          setTimeout(()=> e.currentTarget.textContent = 'Copy', 1200);
        } catch(err) {
          alert('Copy failed: ' + err);
        }
      });
    });

  } catch(err) {
    errEl.textContent = err.message;
    errEl.style.display = 'block';
  }
}

document.getElementById('generate').addEventListener('click', generate);
