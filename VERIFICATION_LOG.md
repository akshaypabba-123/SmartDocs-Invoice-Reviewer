# Verification Log

## Testing Method

I tested six different sample invoices, including normal PDFs, images and messy scans. I compared extracted information with the original invoices and checked the validation messages.

## Test Results

| ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Normal invoice image | Extract invoice details | Details and line items extracted correctly after fixing vendor extraction | Pass |
| TC02 | Duplicate invoice | Display duplicate warning | Duplicate warning displayed | Pass |
| TC03 | Normal text PDF | Extract invoice details | Required fields extracted correctly and checks passed | Pass |
| TC04 | Incorrect total | Display calculation warning | Calculation warning displayed | Pass |
| TC05 | Missing invoice number | Display missing field warning | Missing invoice number warning displayed | Pass |
| TC06 | Messy scanned PDF | Attempt extraction and flag issues | Needs Review displayed; specific extraction errors not recorded | Review required |
| TC07 | Blurry and tilted image | Attempt extraction and flag issues | Needs Review displayed; specific extraction errors not recorded | Review required |
| TC08 | Unsupported ZIP file | Reject unsupported format | Unsupported file format message displayed | Pass |

## Issues Found

### Vendor Name Extraction

Initially, the vendor name was not extracted correctly. I updated the regular expression and enabled multiline matching. After retesting, the vendor name appeared correctly.

### Duplicate Detection

The duplicate warning was initially not displayed. I checked the SQLite records, tested the duplicate detection function and restarted the server. The warning appeared correctly after retesting.

### Messy Invoices

Both messy invoice samples triggered Needs Review. I did not record the individual OCR errors, so their field-level accuracy has not been fully verified.

## Conclusion

The application successfully extracted details from the normal sample invoices, detected calculation errors, identified missing information and displayed duplicate warnings. Messy invoices still require human verification.
