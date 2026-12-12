const historyTable = document.getElementById("calculation-history");
const historyMessage = document.getElementById("history-message");

// Include the access token in protected API requests.
function authHeaders() {
    return {
        "Authorization": `Bearer ${sessionStorage.getItem("access_token")}`
    };
}

// Retrieve and display the current user's saved calculations.
async function loadHistory() {
    historyMessage.textContent = "";
    historyTable.replaceChildren();

    try {
        const response = await fetch("/calculations", {
            headers: authHeaders(),
            cache: "no-store"
        });

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to load calculations");
        }

        const calculations = await response.json();

        if (calculations.length === 0) {
            historyMessage.textContent = "No calculations saved yet.";
            return;
        }

        for (const calculation of calculations) {
            const row = document.createElement("tr");

            const values = [
                calculation.id,
                calculation.operation,
                calculation.operands.join(", "),
                calculation.result
            ];

            // Display values as text instead of raw HTML.
            for (const value of values) {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            }

            const actions = document.createElement("td");

            const viewButton = document.createElement("button");
            viewButton.textContent = "View";
            viewButton.addEventListener("click", () => {
                viewCalculation(calculation.id);
            });

            const editButton = document.createElement("button");
            editButton.textContent = "Edit";
            editButton.addEventListener("click", () => {
                editCalculation(calculation.id);
            });

            const deleteButton = document.createElement("button");
            deleteButton.textContent = "Delete";
            deleteButton.className = "delete-button";
            deleteButton.addEventListener("click", () => {
                deleteCalculation(calculation.id);
            });

            actions.append(viewButton, editButton, deleteButton);
            row.appendChild(actions);
            historyTable.appendChild(row);
        }

    } catch (error) {
        historyMessage.textContent = "Unable to load calculation history.";
    }
}

// Retrieve an individual calculation from the API.
async function getCalculation(id) {
    const response = await fetch(`/calculations/${id}`, {
        headers: authHeaders(),
        cache: "no-store"
    });

    if (response.status === 401) {
        logout();
        return null;
    }

    if (!response.ok) {
        throw new Error("Calculation not found.");
    }

    return await response.json();
}

// Display the details of a selected calculation.
async function viewCalculation(id) {
    try {
        const calculation = await getCalculation(id);

        if (!calculation) {
            return;
        }

        document.getElementById("calculation-details").textContent =
            `Calculation #${calculation.id} | ` +
            `Operation: ${calculation.operation} | ` +
            `Operands: ${calculation.operands.join(", ")} | ` +
            `Result: ${calculation.result} | ` +
            `Created: ${new Date(calculation.created_at).toLocaleString()}`;

    } catch (error) {
        historyMessage.textContent = error.message;
    }
}

async function editCalculation(id) {
    try {
        const calculation = await getCalculation(id);

        if (!calculation) {
            return;
        }

        // Populate the existing form with the selected calculation.
        editingId = calculation.id;

        document.getElementById("operation").value =
            calculation.operation;

        document.getElementById("operand1").value =
            calculation.operands[0];

        document.getElementById("operand2").value =
            calculation.operands[1];

        document.getElementById("calculate-button").textContent =
            "Update Calculation";

        document.getElementById("cancel-edit").hidden = false;

        calculationMessage.textContent = "";
        resultDisplay.textContent = "";

        calculationForm.scrollIntoView({ behavior: "smooth" });

    } catch (error) {
        historyMessage.textContent = error.message;
    }
}

// Request confirmation before permanently deleting a record.
async function deleteCalculation(id) {
    if (!window.confirm("Delete this calculation?")) {
        return;
    }

    try {
        const response = await fetch(`/calculations/${id}`, {
            method: "DELETE",
            headers: authHeaders()
        });

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to delete calculation.");
        }

        if (editingId === id) {
            resetCalculationForm();
        }

        document.getElementById("calculation-details").textContent = "";

        // Refresh the history and report after deletion.
        await loadHistory();
        await loadReport();

        historyMessage.textContent =
            "Calculation deleted successfully.";

    } catch (error) {
        historyMessage.textContent = error.message;
    }
}
