# The Invoice That Almost Got Paid: Akshay Pabba

## The problem, in my words

The council receives many supplier invoices, and employees manually enter invoice details into their payment system. This can lead to incorrect entries, calculation errors and duplicate payments.

I developed SmartDocs to reduce manual work by automatically extracting invoice details and highlighting issues that need human verification.

## Questions I asked (and the answers), and questions I'd still ask

I prepared questions about invoice formats, required fields, duplicate detection, data privacy and payment approval procedures.

Since I did not receive direct answers from the council, I continued development based on my assumptions.

The detailed questions are available in QUESTIONS_AND_ASSUMPTIONS.md.

## Assumptions I made

- Invoices are mainly written in English.
- Invoices are available in PDF, JPG, JPEG or PNG formats.
- Vendor name and invoice number can be used to identify possible duplicates.
- Missing information and incorrect calculations require manual verification.
- Invoice processing should be done locally to protect sensitive information.
- The final payment decision remains with the council employee.

## What I built and how to run it

SmartDocs is a web application that reads supplier invoices, extracts important information and checks for possible errors.

### Features

- Invoice upload.
- PDF text extraction.
- OCR for scanned invoices and images.
- Automatic extraction of vendor name, invoice number, dates and amounts.
- Line-item extraction.
- Invoice calculation validation.
- Duplicate invoice detection.
- Original invoice preview.
- Human review options.

### Technologies Used

- Frontend: HTML, CSS and JavaScript
- Backend: Python and Flask
- OCR: Tesseract
- PDF Processing: PyMuPDF
- Image Processing: Pillow
- Database: SQLite

### How to Run

1. Install Python 3.13 and Tesseract OCR.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Install the required libraries:

```bash
pip install -r requirements.txt
```

5. Make sure Tesseract is installed at the configured location in app.py or available on PATH for non-Windows systems.
6. Run the application:

```bash
python app.py
```

7. Open http://127.0.0.1:5000 in your browser.

The SQLite database is created automatically when the application starts.

## How I checked it works

I tested the application using six different sample invoices, including normal PDFs, scanned documents and blurry images.

I checked the extracted fields, invoice calculations, missing information and duplicate detection.

During testing, I found an issue with vendor name extraction and fixed the regular expression. I also verified duplicate detection by checking the SQLite records and uploading the same invoice again.

The normal invoices were processed successfully. Invoices with incorrect totals or missing information displayed warnings. Both messy invoice samples required further review, although their individual OCR errors were not fully recorded.

The detailed test results are available in VERIFICATION_LOG.md.

## How I used AI tools

I used ChatGPT throughout development for technical guidance, code generation, debugging, explanations and preparing sample invoices.

I set up the project in VS Code, ran the application, checked the outputs and tested the different features on my laptop.

The application uses Tesseract OCR for text recognition, regular expressions for structured extraction and rule-based validation.

## What I'd do next with more time

- Improve extraction accuracy for different invoice layouts.
- Support additional languages and currencies.
- Allow employees to correct extracted information manually.
- Add OCR confidence indicators.
- Store human review decisions permanently.
- Add an invoice history dashboard and user authentication.

## Known Limitations

OCR accuracy depends on the quality and layout of the invoice. Some scanned or blurry documents may require manual verification.

Duplicate detection is based on previously analyzed invoices rather than actual payment records.

Human review decisions are limited to the current session. The application does not initiate any payments.

This is a local development prototype, not a production-ready payment system.

## Demo

[Watch SmartDocs Project Demonstration](https://drive.google.com/file/d/1TRFH3JytLe3TQ3FzVTF8qOp-vWQYu828/view?usp=sharing)
