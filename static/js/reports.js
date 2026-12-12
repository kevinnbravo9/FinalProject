// Retrieve usage statistics for the authenticated user.
async function loadReport() {
    const reportMessage = document.getElementById("report-message");
    const statisticsTable = document.getElementById("operation-statistics");

    reportMessage.textContent = "";

    try {
        const response = await fetch("/reports/usage", {
            headers: authHeaders(),
            cache: "no-store"
        });

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to load statistics.");
        }

        const report = await response.json();

        document.getElementById("total-calculations").textContent =
            report.total_calculations;

        document.getElementById("most-used-operation").textContent =
            report.most_used_operation || "None";

        // Clear the previous statistics before displaying new values.
        statisticsTable.replaceChildren();

        // Display the number of saved calculations for each operation.
        for (const [operation, count] of Object.entries(report.operations)) {
            const row = document.createElement("tr");

            const operationCell = document.createElement("td");
            operationCell.textContent = operation;

            const countCell = document.createElement("td");
            countCell.textContent = count;

            row.append(operationCell, countCell);
            statisticsTable.appendChild(row);
        }

    } catch (error) {
        reportMessage.className = "error";
        reportMessage.textContent = "Unable to load usage statistics.";
    }
}
