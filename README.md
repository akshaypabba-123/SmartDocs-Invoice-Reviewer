# The Invoice That Almost Got Paid: Akshay Pabba

## The problem, in my words

The council receives many supplier invoices, and employees manually enter the invoice details into their payment system. This can lead to incorrect entries, calculation mistakes and duplicate payments.

I built SmartDocs to reduce manual work by extracting invoice information automatically and highlighting issues that need human verification.

## Questions I asked (and the answers), and questions I'd still ask

I did not receive direct answers from the council. I prepared a list of questions about invoice formats, mandatory fields, duplicate detection, data privacy and approval procedures.

These questions are available in the QUESTIONS_AND_ASSUMPTIONS.md file.

## Assumptions I made

- Invoices are mainly written in English.
- Supported formats are PDF, JPG, JPEG and PNG.
- Vendor name and invoice number are used to identify possible duplicates.
- Missing information and calculation errors require manual review.
- Final payment decisions remain with the council employee.

## What I built and how to run it

SmartDocs is a web application that extracts and verifies supplier invoice information.

### Features

- Invoice upload and original document preview.
- PDF text extraction.
- OCR for scanned invoices and images.
- Structured invoice details and line items.
- Calculation validation.
- Duplicate invoice detection using SQLite.
- Human review options.

### Technologies Used

- HTML, CSS and JavaScript
- Python and Flask
- Tesseract OCR
- PyMuPDF
- Pillow
- SQLite

### Setup

1. Install Python 3.13 and Tesseract OCR.
2. Download or clone the project.
3. Open the project folder in VS Code.
4. Install the required libraries:

```bash
pip install flask pymupdf pillow pytesseract
```

5. Run the application:

```bash
python app.py
```

6. Open http://127.0.0.1:5000 in your browser.

## How I checked it works

I tested a sample invoice and compared the extracted details with the original document.

During development, I found an issue with vendor name extraction and corrected the regular expression. I also checked the SQLite database and verified that uploading the same invoice again produces a duplicate warning.

Additional testing with different invoice formats and messy scans is pending.

## How I used AI tools

I used ChatGPT,Claude Ai throughout development for technical guidance, code generation, debugging, explanations and sample invoice creation. I implemented the code in VS Code, ran the application and checked the outputs during development.

The application itself uses Tesseract OCR for text recognition and rule-based logic for extraction and validation.

## What I'd do next with more time

- Improve extraction for different invoice layouts.
- Support additional languages and currencies.
- Allow users to manually correct extracted fields.
- Add OCR confidence indicators.
- Store human review decisions permanently.
- Add user authentication and an invoice history dashboard.
- Integrate with the council's existing payment system.

## Known Limitations

OCR accuracy depends on scan quality and document layout. The current extraction rules may not work for every invoice format. Duplicate detection checks previously analyzed invoices, not actual payment records.

Human review decisions are not stored permanently. The application does not initiate payments.

## Demo

Demo video link to be added before submission.