// freepass/static/js/app.js
async function getToken() {
  return localStorage.getItem('access_token') || null;
}

async function fetchJSON(url, options = {}) {
  // utilise apiFetch si défini
  if (typeof apiFetch === "function") {
    const res = await apiFetch(url, options);
    if (!res.ok) {
      console.error('Fetch error', res.status, await res.text());
      return null;
    }
    return res.json();
  } else {
    // fallback: fetch sans auth
    options.headers = options.headers || {};
    options.headers['Content-Type'] = 'application/json';
    const res = await fetch(url, options);
    if (!res.ok) {
      console.error('Fetch error', res.status, await res.text());
      return null;
    }
    return res.json();
  }
}

async function loadEmployees(){
  const data = await fetchJSON('/api/employees/?limit=10000'); // note chemin simplifié
  if (!data) return;
  const tbody = document.getElementById('employee-table');
  if (!tbody) return; // évite erreurs si on est sur une autre page
  tbody.innerHTML = '';
  (data.results || []).forEach(e=>{
    const tr = document.createElement('tr');
    tr.innerHTML = `<td>${e.matricule}</td>
                    <td>${e.first_name} ${e.last_name}</td>
                    <td>${e.nfc_uid || '-'}</td>
                    <td>
                      <a class="btn btn-sm btn-outline-primary" href="/employee/${e.id}">View</a>
                    </td>`;
    tbody.appendChild(tr);
  });
}

document.addEventListener('DOMContentLoaded', function() {
  loadEmployees();
});
