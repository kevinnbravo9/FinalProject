const profileForm = document.getElementById("profile-form");
const profileMessage = document.getElementById("profile-message");

const passwordForm = document.getElementById("password-form");
const passwordMessage = document.getElementById("password-message");

// Display the authenticated user's profile information.
function displayProfile(user) {
    document.getElementById("profile-username").value = user.username;
    document.getElementById("profile-email").value = user.email;
    document.getElementById("welcome").textContent =
        `Welcome, ${user.username}`;
    document.getElementById("user-email").textContent = user.email;
}

profileForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const username = document.getElementById("profile-username").value.trim();
    const email = document.getElementById("profile-email").value.trim();

    profileMessage.className = "error";
    profileMessage.textContent = "";

    // Validate profile information before submitting it.
    if (username.length < 3) {
        profileMessage.textContent =
            "Username must have at least 3 characters.";
        return;
    }

    try {
        const response = await fetch("/users/me", {
            method: "PUT",
            headers: {
                ...authHeaders(),
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ username, email })
        });

        if (response.status === 401) {
            logout();
            return;
        }

        const data = await response.json();

        if (!response.ok) {
            profileMessage.textContent =
                typeof data.detail === "string"
                    ? data.detail
                    : "Please check your profile information.";
            return;
        }

        // Display the updated information returned by the API.
        displayProfile(data);

        profileMessage.className = "success";
        profileMessage.textContent = "Profile updated successfully.";

    } catch (error) {
        profileMessage.textContent = "Unable to update profile.";
    }
});

passwordForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const currentPassword =
        document.getElementById("current-password").value;

    const newPassword =
        document.getElementById("new-password").value;

    const confirmPassword =
        document.getElementById("confirm-new-password").value;

    passwordMessage.className = "error";
    passwordMessage.textContent = "";

    // Validate the new password and confirmation before submission.
    if (newPassword.length < 8) {
        passwordMessage.textContent =
            "Password must have at least 8 characters.";
        return;
    }

    if (newPassword !== confirmPassword) {
        passwordMessage.textContent = "Passwords do not match.";
        return;
    }

    if (currentPassword === newPassword) {
        passwordMessage.textContent =
            "New password must be different.";
        return;
    }

    try {
        const response = await fetch("/users/me/password", {
            method: "PUT",
            headers: {
                ...authHeaders(),
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                current_password: currentPassword,
                new_password: newPassword
            })
        });

        if (response.status === 401) {
            logout();
            return;
        }

        const data = await response.json();

        if (!response.ok) {
            passwordMessage.textContent =
                typeof data.detail === "string"
                    ? data.detail
                    : "Unable to change password.";
            return;
        }

        // Clear the old session after a successful password change.
        passwordForm.reset();
        sessionStorage.removeItem("access_token");
        dashboard.hidden = true;

        window.alert(
            "Password changed successfully. Please log in again."
        );

        logout();

    } catch (error) {
        passwordMessage.textContent = "Unable to change password.";
    }
});
