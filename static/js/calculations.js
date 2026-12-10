const calculationForm = document.getElementById("calculation-form");
const calculationMessage = document.getElementById("calculation-message");
const resultDisplay = document.getElementById("result");

let editingId = null;

calculationForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const operation = document.getElementById("operation").value;
    const firstValue = document.getElementById("operand1").value;
    const secondValue = document.getElementById("operand2").value;

    calculationMessage.className = "error";
    calculationMessage.textContent = "";
    resultDisplay.textContent = "";

    if (firstValue === "" || secondValue === "") {
        calculationMessage.textContent = "Both numbers are required.";
        return;
    }

    const a = Number(firstValue);
    const b = Number(secondValue);

    if (!Number.isFinite(a) || !Number.isFinite(b)) {
        calculationMessage.textContent = "Enter valid numbers.";
        return;
    }

    if ((operation === "division" || operation === "modulus") && b === 0) {
        calculationMessage.textContent = "The second number cannot be zero.";
        return;
    }

    const isEditing = editingId !== null;
    const url = isEditing
        ? `/calculations/${editingId}`
        : "/calculations";

    try {
        const response = await fetch(url, {
            method: isEditing ? "PUT" : "POST",
            headers: {
                "Authorization": `Bearer ${sessionStorage.getItem("access_token")}`,
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                operation,
                operands: [a, b]
            })
        });

        if (response.status === 401) {
            logout();
            return;
        }

        const data = await response.json();

        if (!response.ok) {
            calculationMessage.textContent =
                typeof data.detail === "string"
                    ? data.detail
                    : "Invalid calculation.";
            return;
        }

        resetCalculationForm();

        resultDisplay.textContent = `Result: ${data.result}`;
        calculationMessage.className = "success";
        calculationMessage.textContent = isEditing
            ? "Calculation updated successfully."
            : "Calculation saved successfully.";

        await loadHistory();
        await loadReport();

    } catch (error) {
        calculationMessage.textContent = "Unable to save calculation.";
    }
});

function resetCalculationForm() {
    editingId = null;
    calculationForm.reset();

    document.getElementById("calculate-button").textContent =
        "Calculate";

    document.getElementById("cancel-edit").hidden = true;
}

document.getElementById("cancel-edit")
    .addEventListener("click", () => {
        resetCalculationForm();
        calculationMessage.textContent = "";
        resultDisplay.textContent = "";
    });
