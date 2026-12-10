const dashboard = document.getElementById("dashboard");
const message = document.getElementById("message");

function logout() {
    dashboard.hidden = true;
    sessionStorage.removeItem("access_token");
    window.location.replace("/login");
}

async function loadDashboard() {
    dashboard.hidden = true;

    const token = sessionStorage.getItem("access_token");

    if (!token) {
        logout();
        return;
    }

    try {
        const response = await fetch("/users/me", {
            headers: {
                "Authorization": `Bearer ${token}`
            },
            cache: "no-store"
        });

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to load profile");
        }

        const user = await response.json();
        displayProfile(user);

        await loadHistory();
        await loadReport();

        if (sessionStorage.getItem("access_token") !== token) {
            return;
        }

        message.textContent = "";
        dashboard.hidden = false;

    } catch (error) {
        message.className = "error";
        message.textContent = "Unable to load dashboard.";
    }
}

document.getElementById("logout-button")
    .addEventListener("click", logout);

window.addEventListener("pageshow", loadDashboard);

window.addEventListener("pagehide", () => {
    dashboard.hidden = true;
});
