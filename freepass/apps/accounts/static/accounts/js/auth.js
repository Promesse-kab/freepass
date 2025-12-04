console.log("Auth.js chargé ✔");

const API_LOGIN = "/api/auth/token/";
const API_REGISTER = "/api/auth/register/";
const API_REFRESH = "/api/auth/token/refresh/";
const REDIRECT_AFTER_LOGIN = "/employees/";

// -------------------------------------------------------------
// Sauvegarde tokens
// -------------------------------------------------------------
function saveTokens(access, refresh, user) {
    localStorage.setItem("access_token", access);
    localStorage.setItem("refresh_token", refresh);
    localStorage.setItem("user", JSON.stringify(user));
}

// -------------------------------------------------------------
// FONCTION FETCH AVEC AUTH & AUTO-RÉFRESH
// -------------------------------------------------------------
async function fetchWithAuth(url, options = {}) {
    let access = localStorage.getItem("access_token");

    options.headers = options.headers || {};
    options.headers["Content-Type"] = "application/json";

    if (access) {
        options.headers["Authorization"] = `Bearer ${access}`;
    }

    let res = await fetch(url, options);

    // Token expiré ?
    if (res.status === 401) {
        const refresh = localStorage.getItem("refresh_token");
        if (!refresh) {
            logout();
            return;
        }

        // Rafraîchir
        const refreshRes = await fetch(API_REFRESH, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ refresh })
        });

        if (refreshRes.ok) {
            const newTokens = await refreshRes.json();
            localStorage.setItem("access_token", newTokens.access);

            options.headers["Authorization"] = `Bearer ${newTokens.access}`;
            return fetch(url, options); // rejouer la requête
        } else {
            logout();
        }
    }

    return res;
}

// -------------------------------------------------------------
// LOGIN
// -------------------------------------------------------------
document.addEventListener("DOMContentLoaded", () => {
    const loginForm = document.querySelector("#login-form");

    if (loginForm) {
        loginForm.addEventListener("submit", async (e) => {
            e.preventDefault();

            const username = document.getElementById("username").value;
            const password = document.getElementById("password").value;

            const res = await fetch(API_LOGIN, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ username, password })
            });

            const data = await res.json();
            const errorBox = document.getElementById("login-error");

            if (!res.ok) {
                errorBox.textContent = data.detail || "Erreur de connexion";
                errorBox.classList.remove("hidden");
                return;
            }

            saveTokens(data.access, data.refresh, data.user);
            window.location.href = REDIRECT_AFTER_LOGIN;
        });
    }

    // ---------------------------------------------------------
    // REGISTER
    // ---------------------------------------------------------
    const registerForm = document.querySelector("#register-form");

    if (registerForm) {
        registerForm.addEventListener("submit", async (e) => {
            e.preventDefault();

            const body = {
                first_name: document.getElementById("first_name").value,
                last_name: document.getElementById("last_name").value,
                username: document.getElementById("username").value,
                email: document.getElementById("email").value,
                password: document.getElementById("password").value,
                role: "agent"
            };

            const res = await fetch(API_REGISTER, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(body)
            });

            const data = await res.json();
            const err = document.getElementById("register-error");

            if (!res.ok) {
                err.textContent = data.detail || "Erreur d'inscription";
                err.classList.remove("hidden");
                return;
            }

            alert("Compte créé ! Vous pouvez vous connecter.");
            window.location.href = "/login/";
        });
    }
});

// -------------------------------------------------------------
// Logout
// -------------------------------------------------------------
function logout() {
    localStorage.clear();
    window.location.href = "/login/";
}
