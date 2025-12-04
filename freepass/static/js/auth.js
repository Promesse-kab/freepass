// freepass/static/js/auth.js
const API_REFRESH_URL = "/api/auth/token/refresh/";

function getAccess() {
    return localStorage.getItem("access_token");
}

function getRefresh() {
    return localStorage.getItem("refresh_token");
}

function saveTokens(access, refresh = null) {
    localStorage.setItem("access_token", access);
    if (refresh) localStorage.setItem("refresh_token", refresh);
}

async function refreshToken() {
    const refresh = getRefresh();
    if (!refresh) return null;

    const res = await fetch(API_REFRESH_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ refresh }),
    });

    if (!res.ok) return null;

    const data = await res.json();
    saveTokens(data.access);
    return data.access;
}

/** Middleware fetch */
async function apiFetch(url, options = {}) {
    options.headers = options.headers || {};
    options.headers["Content-Type"] = "application/json";

    let access = getAccess();
    if (access) options.headers["Authorization"] = `Bearer ${access}`;

    let response = await fetch(url, options);

    // Si le token est expiré → essayer refresh
    if (response.status === 401 && getRefresh()) {
        const newAccess = await refreshToken();

        if (newAccess) {
            options.headers["Authorization"] = `Bearer ${newAccess}`;
            response = await fetch(url, options);  // RETENTE
        }
    }

    return response;
}
