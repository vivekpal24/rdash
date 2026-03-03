# OCR Invoice Extractor

A Python script to extract structured data from PDF invoices. It handles both native PDFs (where text is selectable) and scanned PDFs (using OCR).

## Setup Instructions

1. **Create and activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **System Dependencies**
   - **Tesseract OCR**: Required for text recognition on scanned PDFs.
   - **Poppler**: Required by `pdf2image` to convert PDF pages into images.
   - Make sure both are installed and added to your system PATH, or set them in a `.env` file based on `.env.example`.

3. **Install Python packages**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

**Process a specific invoice:**
```bash
python src/main.py --input path/to/invoice.pdf
```

**Batch process all invoices in the input folder:**
Put your PDFs into `data/input/` and run:
```bash
python src/main.py
```

The extracted JSON files will be saved in `data/output/`.

## How it works
1. **Routing**: `pdfplumber` checks if the PDF has text. If it's just an image scan, it routes to the OCR pipeline.
2. **OCR**: `pdf2image` converts the PDF to images, `OpenCV` cleans them up, and `pytesseract` extracts the text.
3. **Parsing**: A custom regex engine looks for the header fields and parses the line item tables.
4. **Validation**: Pydantic validates the extracted data against the requested JSON schema.

## Limitations
- Complex tabular layouts or heavily degraded scans might cause the regex parser to miss rows or misread characters.
- For production use on varied formats, an ML layout parser like LayoutLM might be more reliable than pure regex.
