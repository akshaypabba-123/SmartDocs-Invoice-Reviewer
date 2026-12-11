
from decimal import Decimal, InvalidOperation

def to_amount(value):
    try:
        amount = Decimal(str(value).replace(",", ""))

        if amount.is_finite():
            return amount

    except (InvalidOperation, ValueError):
        pass

    return None


def validate_invoice(details, items):
    warnings = []

    required_fields = {
        "vendor": "Vendor name",
        "invoice_number": "Invoice number",
        "invoice_date": "Invoice date",
        "due_date": "Due date"
    }

    for field, name in required_fields.items():
        if not details.get(field):
            warnings.append(name + " is missing.")

    subtotal = to_amount(details.get("subtotal"))
    tax = to_amount(details.get("tax"))
    total = to_amount(details.get("total"))

    if subtotal is None:
        warnings.append("Subtotal is missing or invalid.")

    if tax is None:
        warnings.append("Tax amount is missing or invalid.")

    if total is None:
        warnings.append("Total amount is missing or invalid.")

    if subtotal is not None and tax is not None and total is not None:
        if abs(subtotal + tax - total) > Decimal("0.01"):
            warnings.append("Subtotal and tax do not match the total.")

    if not items:
        warnings.append("Line items could not be extracted.")

    else:
        item_sum = Decimal("0")
        all_amounts_valid = True

        for item in items:
            quantity = to_amount(item.get("quantity"))
            price = to_amount(item.get("unit_price"))
            amount = to_amount(item.get("amount"))

            if quantity is None or price is None or amount is None:
                warnings.append("Invalid line item values.")
                all_amounts_valid = False
                continue

            if abs(quantity * price - amount) > Decimal("0.01"):
                warnings.append(
                    "Incorrect amount for " + item["description"]
                )

            item_sum += amount

        if subtotal is not None and all_amounts_valid:
            if abs(item_sum - subtotal) > Decimal("0.01"):
                warnings.append(
                    "Line item amounts do not match subtotal."
                )

    return {
        "status": "Needs Review" if warnings else "Checks Passed",
        "warnings": warnings
    }
