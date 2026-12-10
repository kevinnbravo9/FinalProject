const form = document.getElementById("register-form");
const message = document.getElementById("message");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const username = document.getElementById("username").value.trim();
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;
    const confirmPassword =
        document.getElementById("confirm-password").value;

    message.className = "error";
    message.textContent = "";

    if (username.length < 3) {
        message.textContent = "Username must have at least 3 characters.";
        return;
    }

    if (password.length < 8) {
        message.textContent = "Password must have at least 8 characters.";
        return;
    }

    if (password !== confirmPassword) {
        message.textContent = "Passwords do not match.";
        return;
    }

    try {
        const response = await fetch("/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                username,
                email,
                password
            })
        });

        const data = await response.json();

        if (!response.ok) {
            message.textContent = typeof data.detail === "string"
                ? data.detail
                : "Please check your registration information.";
            return;
        }

        window.location.href = "/login";

    } catch (error) {
        message.textContent = "Unable to connect. Please try again.";
    }
});
