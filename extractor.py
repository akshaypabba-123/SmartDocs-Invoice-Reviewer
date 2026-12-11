
import re

def find_value(pattern, text):
    match = re.search(
        pattern, text, re.IGNORECASE | re.MULTILINE
    )

    if match:
        return match.group(1).strip()

    return None


def extract_details(text):
    details = {
        "vendor": find_value(
            r"^[ \t]*(?:Vendor|Supplier)[ \t]*:[ \t]*([^\r\n]+)", text
        ),

        "invoice_number": find_value(
            r"Invoice (?:Number|No\.?)[ \t]*[:#]?[ \t]*([A-Z0-9/-]+)", text
        ),

        "invoice_date": find_value(
            r"Invoice Date[ \t]*:[ \t]*([0-9/.-]+)", text
        ),

        "due_date": find_value(
            r"Due Date[ \t]*:[ \t]*([0-9/.-]+)", text
        ),

        "subtotal": find_value(
            r"Subtotal[ \t]*:[ \t]*(?:GBP|£|USD|\$|INR|₹)?[ \t]*([\d,]+\.\d{2})", text
        ),

        "tax": find_value(
            r"(?:VAT|Tax)[ \t]*:[ \t]*(?:GBP|£|USD|\$|INR|₹)?[ \t]*([\d,]+\.\d{2})", text
        ),

        "total": find_value(
            r"\b(?:Grand Total|Total)[ \t]*:[ \t]*(?:GBP|£|USD|\$|INR|₹)?[ \t]*([\d,]+\.\d{2})", text
        )
    }

    return details

def extract_items(text):
    items = []

    pattern = r"^(.+?)[ \t]+(\d+)[ \t]+([\d,]+\.\d{2})[ \t]+([\d,]+\.\d{2})[ \t]*$"

    for line in text.splitlines():
        match = re.match(pattern, line.strip())

        if match:
            items.append({
                "description": match.group(1).strip(),
                "quantity": int(match.group(2)),
                "unit_price": match.group(3),
                "amount": match.group(4)
            })

    return items
