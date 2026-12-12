const form = document.getElementById("login-form");
const message = document.getElementById("message");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const username = document.getElementById("username").value.trim();
    const password = document.getElementById("password").value;

    message.className = "error";
    message.textContent = "";

    // Encode credentials in the format expected by the login API.
    const credentials = new URLSearchParams();
    credentials.append("username", username);
    credentials.append("password", password);

    try {
        const response = await fetch("/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/x-www-form-urlencoded"
            },
            body: credentials
        });

        const data = await response.json();

        if (!response.ok) {
            message.textContent = typeof data.detail === "string"
                ? data.detail
                : "Unable to log in.";
            return;
        }

        // Store the access token for the current browser session.
        sessionStorage.setItem("access_token", data.access_token);
        window.location.href = "/dashboard";

    } catch (error) {
        message.textContent = "Unable to connect. Please try again.";
    }
});
