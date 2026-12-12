const dashboard = document.getElementById("dashboard");
const message = document.getElementById("message");

// Remove the session token and hide protected information.
function logout() {
    dashboard.hidden = true;
    sessionStorage.removeItem("access_token");
    window.location.replace("/login");
}

// Verify authentication before displaying the dashboard.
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

        // Keep the dashboard hidden if the session has changed.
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

// Recheck authentication when returning through browser history.
window.addEventListener("pageshow", loadDashboard);

// Hide dashboard information before leaving the page.
window.addEventListener("pagehide", () => {
    dashboard.hidden = true;
});
