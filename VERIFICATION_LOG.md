# Verification Log

## Testing Method

I uploaded sample invoices and compared the extracted information with the original invoice. I also checked the calculation and duplicate detection features.

## Test Cases

| ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Normal invoice image | Extract invoice details | Details extracted correctly after fixing vendor extraction | Pass |
| TC02 | Duplicate invoice | Display duplicate warning | Duplicate warning displayed | Pass |
| TC03 | Normal PDF | Extract invoice details | Not yet tested | Pending |
| TC04 | Incorrect total | Display calculation warning | Not yet tested | Pending |
| TC05 | Missing invoice number | Display missing field warning | Not yet tested | Pending |
| TC06 | Messy scanned PDF | Extract available information | Not yet tested | Pending |
| TC07 | Blurry invoice image | Attempt OCR extraction | Not yet tested | Pending |

## Issues Found and Fixed

### Vendor Name Extraction

The vendor name was initially missing. I updated the regular expression and enabled multiline matching. After retesting, the vendor name appeared correctly.

### Duplicate Detection

The duplicate warning was initially not displayed. I checked the SQLite database, tested the duplicate detection function and restarted the server. The warning appeared correctly after retesting.

## Limitations

OCR accuracy depends on image quality and invoice layout. Some invoices may require manual verification.