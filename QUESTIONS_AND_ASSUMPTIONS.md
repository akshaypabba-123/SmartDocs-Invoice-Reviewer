# Questions & Assumptions

## Questions I would ask the council

1. What types of invoices do you receive regularly?
2. Which invoice details are important for payment approval?
3. How do you currently identify duplicate invoices?
4. What happens if an invoice contains missing or incorrect information?
5. Are there any restrictions on storing invoice data?
6. Do you receive invoices in different languages?
7. Who is responsible for verifying and approving invoices?

## Assumptions I made

- Invoices are mainly in English and available in PDF, JPG or PNG formats.
- Vendor name, invoice number, dates, line items and amounts are important details.
- Invoices with the same vendor name and invoice number are considered possible duplicates.
- Missing information and incorrect calculations require manual verification.
- Employees should check the original invoice before approval.
- Invoice processing is done locally to protect sensitive information.
- SQLite is sufficient for storing invoice history in this prototype.
- The application does not make actual payments.
- Human review decisions are limited to the current session.

## My Approach

My main aim was to reduce manual work and help employees identify invoice errors and duplicate invoices. I wanted to build a simple application that makes invoice verification easier while keeping the final decision with the employee.