# Invoice Extraction Assessment - Write-up

## Approach
This project extracts structured data from PDF invoices. The code is split into a few main parts:
1. **PDF Reading**: I used `pdfplumber` to check if the PDF has selectable text. Since the provided `sample_invoice.pdf` is just a scanned image, the code falls back to OCR.
2. **OCR**: I used `pdf2image` to convert the PDF pages into images, and then ran them through `OpenCV` (for basic thresholding and cleanup) and `pytesseract` to extract the raw text.
3. **Parsing**: I wrote a custom parser using regular expressions to find the specific fields requested (Invoice Number, Date, Delivery Note, etc.) and to extract the line items from the table.
4. **Data Validation**: I used `pydantic` to make sure the extracted data matches the exact JSON schema required by the assignment and that numbers are correctly typed as floats/ints.

## Assumptions & Challenges
* **Layout Assumptions**: The parser assumes a standard top-to-bottom layout where header info comes before the table. The regex looks for tabular formats (quantity, price, amount) rather than hardcoded coordinates, so it should work on similar invoices.
* **OCR Quality**: The sample PDF has a complex grid that Tesseract struggled with a bit. For example, it missed or merged some rows and occasionally misread characters (like reading 'nos' as '0s'). I adjusted the regex to handle these common OCR artifacts as best as possible without hardcoding specific item rows.
* **Future Improvements**: For a production system with many different invoice formats, it would be better to use an ML-based layout parser (like LayoutLM) instead of regex, as regex can be fragile when layouts change drastically.
