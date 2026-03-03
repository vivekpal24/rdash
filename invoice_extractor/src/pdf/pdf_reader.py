import logging
import pdfplumber
import os

logger = logging.getLogger(__name__)

class PDFReader:
    """Handles PDF file operations: loading, reading, and detecting scanned documents."""

    def __init__(self, filepath: str):
        self.filepath = filepath
        self.pdf = self.load_pdf()

    def load_pdf(self) -> pdfplumber.PDF | None:
        """Safely loads a PDF file using pdfplumber."""
        if not os.path.exists(self.filepath):
            logger.error(f"File not found: {self.filepath}")
            raise FileNotFoundError(f"File not found: {self.filepath}")
        
        try:
            pdf = pdfplumber.open(self.filepath)
            logger.info(f"Successfully loaded PDF: {self.filepath}")
            return pdf
        except Exception as e:
            logger.error(f"Failed to load PDF {self.filepath}: {e}")
            raise e

    def is_scanned_pdf(self) -> bool:
        """
        Detects whether the PDF is a scanned document (image-based) 
        or a native document (contains selectable text).
        """
        if not self.pdf:
            return False
            
        try:
            # Check the first page for text presence
            first_page = self.pdf.pages[0]
            text = first_page.extract_text()
            
            # If there's barely any text, it's likely scanned
            if not text or len(text.strip()) < 10:
                logger.info("Detected scanned PDF (no/minimal selectable text found).")
                return True
                
            logger.info("Detected native PDF (selectable text found).")
            return False
        except Exception as e:
            logger.error(f"Error determining PDF type: {e}")
            # Err on the side of caution: treat as scanned so OCR picks it up
            return True

    def extract_text(self) -> str | None:
        """
        Extracts text from a native PDF.
        Returns cleaned, normalized text or None if extraction fails/is scanned.
        """
        if not self.pdf:
            return None

        if self.is_scanned_pdf():
            logger.warning("Attempted to extract text from a scanned PDF natively.")
            return None

        extracted_text = []
        try:
            for i, page in enumerate(self.pdf.pages):
                logger.debug(f"Extracting text from page {i + 1}")
                text = page.extract_text()
                if text:
                    # Clean/normalize text strings lightly
                    clean_text = "\n".join([line.strip() for line in text.split("\n") if line.strip()])
                    extracted_text.append(clean_text)
            
            full_text = "\n\n".join(extracted_text)
            logger.info("Successfully extracted text from native PDF.")
            return full_text
            
        except Exception as e:
            logger.error(f"Error extracting text from PDF: {e}")
            return None

    def close(self):
        """Closes the PDF file safely."""
        if self.pdf:
            self.pdf.close()
            logger.debug(f"Closed PDF instance for: {self.filepath}")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
