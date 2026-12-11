
const form = document.getElementById("invoiceForm");
const statusText = document.getElementById("status");
const result = document.getElementById("result");

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const fileInput = document.getElementById("invoiceFile");
    const file = fileInput.files[0];

    if (!file) {
        statusText.textContent = "Please select an invoice.";
        return;
    }

    const formData = new FormData();
    formData.append("invoice", file);

    statusText.textContent = "Analyzing your invoice...";
    result.textContent = "";

    const button = form.querySelector("button");
    button.disabled = true;
    fileInput.disabled = true;

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to analyze invoice.");
        }

        statusText.textContent = "Invoice analyzed successfully.";

        displayValidation(data.validation);
        displayDetails(data.details);
        displayItems(data.items);
        displayRawText(data.text);
        displayReview(data.validation);

    } catch (error) {
        statusText.textContent = error.message;
    } finally {
        button.disabled = false;
        fileInput.disabled = false;
    }
});

function displayValidation(validation) {
    const box = document.createElement("div");
    const heading = document.createElement("h2");

    heading.textContent = validation.status;
    box.style.padding = "20px";
    box.style.borderRadius = "8px";
    box.style.marginBottom = "25px";

    box.appendChild(heading);

    if (validation.warnings.length === 0) {
        box.style.backgroundColor = "#e8f5e9";

        const message = document.createElement("p");
        message.textContent = "All implemented checks have passed.";
        box.appendChild(message);

    } else {
        box.style.backgroundColor = "#fff3e0";

        const list = document.createElement("ul");

        for (const warning of validation.warnings) {
            const item = document.createElement("li");
            item.textContent = warning;
            list.appendChild(item);
        }

        box.appendChild(list);
    }

    const note = document.createElement("p");
    note.textContent = "Verify the original invoice before approving payment.";
    box.appendChild(note);

    result.appendChild(box);
}

function displayDetails(details) {
    const heading = document.createElement("h2");
    heading.textContent = "Extracted Invoice Details";
    result.appendChild(heading);

    const table = document.createElement("table");

    const fields = {
        vendor: "Vendor Name",
        invoice_number: "Invoice Number",
        invoice_date: "Invoice Date",
        due_date: "Due Date",
        subtotal: "Subtotal",
        tax: "Tax",
        total: "Total Amount"
    };

    for (const key in fields) {
        const row = table.insertRow();

        row.insertCell().textContent = fields[key];

        const value = row.insertCell();
        value.textContent = details[key] || "Needs Review";

        if (!details[key]) {
            value.style.color = "#b45309";
        }
    }

    result.appendChild(table);
}

function displayItems(items) {
    const heading = document.createElement("h2");
    heading.textContent = "Invoice Line Items";
    result.appendChild(heading);

    if (!items || items.length === 0) {
        const message = document.createElement("p");
        message.textContent = "Line items could not be identified. Manual review required.";
        message.style.color = "#b45309";
        result.appendChild(message);
        return;
    }

    const table = document.createElement("table");
    table.className = "items-table";

    const header = table.createTHead().insertRow();

    const columns = [
        "Description",
        "Quantity",
        "Unit Price",
        "Amount"
    ];

    for (const column of columns) {
        const th = document.createElement("th");
        th.textContent = column;
        header.appendChild(th);
    }

    for (const item of items) {
        const row = table.insertRow();

        row.insertCell().textContent = item.description;
        row.insertCell().textContent = item.quantity;
        row.insertCell().textContent = item.unit_price;
        row.insertCell().textContent = item.amount;
    }

    result.appendChild(table);
}

function displayRawText(rawText) {
    const original = document.createElement("details");

    const summary = document.createElement("summary");
    summary.textContent = "View Extracted Text";

    const text = document.createElement("pre");
    text.textContent = rawText;

    original.append(summary, text);
    result.appendChild(original);
}

function displayReview(validation) {
    const section = document.createElement("div");
    section.style.marginTop = "30px";

    const heading = document.createElement("h2");
    heading.textContent = "Human Review";

    const label = document.createElement("label");
    const checkbox = document.createElement("input");

    checkbox.type = "checkbox";

    label.append(
        checkbox,
        " I have checked the original invoice."
    );

    const buttons = document.createElement("div");
    buttons.style.marginTop = "20px";

    const reviewed = document.createElement("button");
    reviewed.textContent = "Mark as Reviewed";
    reviewed.style.backgroundColor = "#166534";
    reviewed.disabled = true;

    const flagged = document.createElement("button");
    flagged.textContent = "Flag for Review";
    flagged.style.backgroundColor = "#b45309";
    flagged.style.marginLeft = "10px";

    const message = document.createElement("p");

    checkbox.addEventListener("change", function () {
        reviewed.disabled =
            !checkbox.checked ||
            validation.warnings.length > 0;
    });

    reviewed.addEventListener("click", function () {
        message.textContent =
            "Marked as reviewed for this session. No payment initiated.";
        message.style.color = "#166534";
    });

    flagged.addEventListener("click", function () {
        message.textContent =
            "Flagged for further investigation for this session.";
        message.style.color = "#b45309";
    });

    if (validation.warnings.length > 0) {
        message.textContent =
            "Resolve the invoice warnings before marking it as reviewed.";
    }

    buttons.append(reviewed, flagged);
    section.append(heading, label, buttons, message);

    result.appendChild(section);
}
