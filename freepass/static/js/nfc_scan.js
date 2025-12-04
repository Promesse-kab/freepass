// nfc_scan.js

// Utilitaires de DOM
const statusEl = document.getElementById('status');
const resultEl = document.getElementById('result');
const scanBtn = document.getElementById('scan-btn');
const stopBtn = document.getElementById('stop-btn');
const writeEmployeeBtn = document.getElementById('write-employee-btn');
const grantBtn = document.getElementById('grant-btn');

function setStatus(html) { statusEl.innerHTML = html; }
function clearResult() { resultEl.innerHTML = ''; }

// --- Vérification support WebNFC + permission API
async function ensureNfcAvailable() {
  if (!('NDEFReader' in window)) {
    setStatus(`<div class="alert alert-danger">WebNFC non supporté par ce navigateur (utilise Chrome Android).</div>`);
    scanBtn.disabled = true;
    writeEmployeeBtn.disabled = true;
    return false;
  }
  // vérifier permission via Permissions API (may throw on some browsers)
  try {
    const perm = await navigator.permissions.query({ name: 'nfc' });
    if (perm && perm.state === 'granted') {
      grantBtn.classList.add('d-none');
      return true;
    } else {
      // montrer bouton d'autorisation
      grantBtn.classList.remove('d-none');
      grantBtn.onclick = async () => {
        // action utilisateur pour déclencher la popup de permission
        try {
          const temp = new AbortController();
          const ndef = new NDEFReader();
          await ndef.scan({ signal: temp.signal });
          setTimeout(() => temp.abort(), 1200);
          grantBtn.classList.add('d-none');
          setStatus('<div class="alert alert-success">Permission NFC accordée (temporaire).</div>');
        } catch (e) {
          console.error('Grant error', e);
          Swal.fire('Erreur', 'Impossible d’obtenir la permission NFC : ' + (e && e.message), 'error');
        }
      };
      return false;
    }
  } catch (e) {
    // Certains Chrome peuvent rejeter la query; on continue en affichant le bouton grant pour forcer scan temporaire
    grantBtn.classList.remove('d-none');
    grantBtn.onclick = async () => {
      try {
        const temp = new AbortController();
        const ndef = new NDEFReader();
        await ndef.scan({ signal: temp.signal });
        setTimeout(() => temp.abort(), 1200);
        grantBtn.classList.add('d-none');
        setStatus('<div class="alert alert-success">Permission NFC accordée (temporaire).</div>');
      } catch (err) {
        Swal.fire('Erreur', 'Impossible d’obtenir la permission NFC : ' + (err && err.message), 'error');
      }
    };
    return false;
  }
}

// --- Fonction affichage employé
function displayEmployee(emp) {
  // gérer la photo (URL absolue si commence par /)
  let photo = emp.photo || '/static/images/user.png';
  if (photo.startsWith('/')) {
    // construire URL absolue depuis host actuel
    photo = `${location.origin}${photo}`;
  }
  resultEl.innerHTML = `
    <div class="card p-3 shadow-sm">
      <div class="d-flex gap-3">
        <img class="employee-photo" src="${photo}" alt="photo">
        <div>
          <h4 class="mb-1">${emp.first_name} ${emp.last_name}</h4>
          <p class="mb-1"><strong>Matricule:</strong> ${emp.matricule}</p>
          <p class="mb-1"><strong>NFC:</strong> ${emp.nfc_uid || '-'}</p>
          <p class="mb-1"><strong>Email:</strong> ${emp.email || '-'}</p>
          <p class="mb-1"><strong>Téléphone:</strong> ${emp.phone || '-'}</p>
        </div>
      </div>
    </div>
  `;
}

// --- Scan badge (action utilisateur obligatoire)
let currentController = null;
async function startScan() {
  clearResult();
  setStatus('<div class="alert alert-info">Prêt pour scanner... Approchez le tag</div>');

  if (!('NDEFReader' in window)) {
    Swal.fire('Erreur', 'WebNFC non supporté', 'error');
    return;
  }

  try {
    currentController = new AbortController();
    const ndef = new NDEFReader();
    await ndef.scan({ signal: currentController.signal });

    ndef.onreadingerror = () => {
      setStatus('<div class="alert alert-danger">Erreur lecture tag NFC</div>');
    };

    ndef.onreading = async (event) => {
      // stop après le premier
      try { currentController.abort(); } catch(e){}

      const uid = event.serialNumber;
      setStatus(`<div class="alert alert-warning">UID détecté : ${uid} — Recherche dans l\'API...</div>`);

      // Appel API Django lookup_nfc
      try {
        const res = await fetch(`/api/employees/lookup_nfc/?nfc_uid=${encodeURIComponent(uid)}`);
        const data = await res.json();
        if (res.ok) {
          displayEmployee(data);
          Swal.fire('Accès', 'Employé trouvé', 'success');
        } else {
          // pas trouvé
          resultEl.innerHTML = `<div class="card p-3 shadow-sm border-danger"><h5 class="text-danger">Badge inconnu</h5><p>UID: ${uid}</p></div>`;
          Swal.fire('Accès refusé', 'Badge inconnu', 'error');
        }
      } catch (err) {
        console.error('API error', err);
        Swal.fire('Erreur', 'Impossible de contacter l\'API : ' + (err && err.message), 'error');
      }
    };
  } catch (err) {
    console.error('scan start error', err);
    Swal.fire('Erreur WebNFC', err.message || err, 'error');
    setStatus('<div class="alert alert-danger">Impossible de démarrer le scan NFC</div>');
  }
}

// --- Stop scan
function stopScan() {
  if (currentController) {
    try { currentController.abort(); } catch(e) {}
    currentController = null;
  }
  setStatus('<div class="alert alert-secondary">Scan arrêté</div>');
}

// --- Ecrire payload employé sur tag (ex: écrire JSON simple)
// Ici on prend l'employé affiché dans resultEl (on peut aussi récupérer via sélection)
async function writeCurrentEmployeeToTag() {
  // récupérer l'UID ou l'ID d'employé affiché : pour l'exemple, on va demander à l'API d'un employee ID fixe
  // Remplace par ton flow : par exemple, affiche un select d'employés, ou précharge l'employee courant.
  const employeeId = prompt("ID de l'employé à écrire sur le tag (ex: 1) — ou annuler");
  if (!employeeId) return;

  try {
    // récupérer l'employé côté API pour former le payload
    const resp = await fetch(`/api/employees/${employeeId}/`);
    if (!resp.ok) { Swal.fire('Erreur', 'Employé introuvable', 'error'); return; }
    const emp = await resp.json();

    // payload simple
    const payload = {
      id: emp.id,
      matricule: emp.matricule,
      first_name: emp.first_name,
      last_name: emp.last_name
    };

    if (!('NDEFReader' in window)) { Swal.fire('Erreur', 'WebNFC non supporté', 'error'); return; }

    const ndef = new NDEFReader();
    await ndef.write({
      records: [{ recordType: 'mime', mediaType: 'application/json', data: JSON.stringify(payload) }]
    });

    Swal.fire('OK', 'Employé écrit sur le tag', 'success');

  } catch (err) {
    console.error('write error', err);
    Swal.fire('Erreur écriture', err.message || err, 'error');
  }
}

// --- Bind buttons
scanBtn.addEventListener('click', async () => {
  // action utilisateur garantissant que permission sera demandée
  await ensureNfcAvailable();
  startScan();
});
stopBtn.addEventListener('click', () => stopScan());
writeEmployeeBtn.addEventListener('click', async () => {
  await ensureNfcAvailable();
  writeCurrentEmployeeToTag();
});

// Init status
(async () => {
  const ok = await ensureNfcAvailable();
  if (!ok) setStatus('<div class="alert alert-warning">Cliquez sur "Autoriser NFC" pour activer la permission.</div>');
  else setStatus('<div class="alert alert-success">NFC prêt</div>');
})();
