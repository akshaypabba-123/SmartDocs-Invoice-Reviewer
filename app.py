
from flask import Flask, render_template, request, jsonify
import pymupdf
import pytesseract
from PIL import Image
import io
import os

from extractor import extract_details, extract_items
from validator import validate_invoice
from database import init_db, check_duplicate

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

init_db()

if os.name == "nt":
    pytesseract.pytesseract.tesseract_cmd = (
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )


@app.route("/")
def home():
    return render_template("index.html")


def read_invoice(invoice):
    text = ""
    filename = invoice.filename.lower()

    if filename.endswith(".pdf"):
        with pymupdf.open(stream=invoice.read(), filetype="pdf") as pdf:
            for page in pdf:
                page_text = page.get_text(sort=True)

                if not page_text.strip():
                    pix = page.get_pixmap(dpi=300)
                    image = Image.open(io.BytesIO(pix.tobytes("png")))
                    page_text = pytesseract.image_to_string(
                        image, timeout=30
                    )

                text += page_text + "\n"

    elif filename.endswith((".png", ".jpg", ".jpeg")):
        image = Image.open(invoice.stream)
        text = pytesseract.image_to_string(image, timeout=30)

    return text.strip()


@app.route("/analyze", methods=["POST"])
def analyze():
    invoice = request.files.get("invoice")

    if not invoice or not invoice.filename:
        return jsonify({"error": "Please upload an invoice."}), 400

    if not invoice.filename.lower().endswith(
        (".pdf", ".png", ".jpg", ".jpeg")
    ):
        return jsonify({"error": "Unsupported file format."}), 400

    try:
        text = read_invoice(invoice)

        if not text:
            return jsonify({"error": "No readable text found."}), 400

        details = extract_details(text)
        items = extract_items(text)
        validation = validate_invoice(details, items)

        duplicate = check_duplicate(
            details.get("vendor"),
            details.get("invoice_number"),
            details.get("total")
        )

        if duplicate is True:
            validation["warnings"].append(
                "Possible duplicate invoice. This vendor and invoice number already exist."
            )

        elif duplicate is None:
            validation["warnings"].append(
                "Duplicate check unavailable due to missing invoice details."
            )

        if validation["warnings"]:
            validation["status"] = "Needs Review"

        return jsonify({
            "text": text,
            "details": details,
            "items": items,
            "validation": validation,
            "duplicate": duplicate
        })

    except Exception:
        app.logger.exception("Invoice processing failed")
        return jsonify({
            "error": "Unable to process the invoice."
        }), 400


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "error": "File is too large. Maximum upload size is 10 MB."
    }), 413


if __name__ == "__main__":
    app.run(debug=True)
