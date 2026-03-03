import logging
from abc import ABC, abstractmethod
from src.pdf.pdf_reader import PDFReader
from src.ocr.ocr_engine import OCREngine

logger = logging.getLogger(__name__)

class ExtractionStrategy(ABC):
    """Abstract base class for text extraction strategies."""
    
    @abstractmethod
    def extract_text(self, filepath: str) -> str | None:
        pass

class NativePDFExtractionStrategy(ExtractionStrategy):
    """Strategy for extracting text directly from native PDFs."""
    
    def extract_text(self, filepath: str) -> str | None:
        logger.info(f"[Strategy: Native PDF] Attempting extraction for {filepath}")
        try:
            with PDFReader(filepath) as reader:
                return reader.extract_text()
        except Exception as e:
            logger.error(f"[Strategy: Native PDF] Extraction failed: {e}")
            return None

class OCRExtractionStrategy(ExtractionStrategy):
    """Strategy for extracting text using Optical Character Recognition."""
    
    def __init__(self):
        self.ocr_engine = OCREngine()
        
    def extract_text(self, filepath: str) -> str | None:
        logger.info(f"[Strategy: OCR] Attempting extraction for {filepath}")
        try:
            return self.ocr_engine.process_document(filepath)
        except Exception as e:
            logger.error(f"[Strategy: OCR] Extraction failed: {e}")
            return None

class TextExtractionService:
    """Service that decides and executes the appropriate extraction strategy."""
    
    def __init__(self):
        self.native_strategy = NativePDFExtractionStrategy()
        self.ocr_strategy = OCRExtractionStrategy()

    def process_file(self, filepath: str) -> str | None:
        """Determines if the PDF is scanned or native and applies the correct strategy."""
        is_scanned = True
        
        # Fast detection first
        try:
            with PDFReader(filepath) as reader:
                is_scanned = reader.is_scanned_pdf()
        except Exception as e:
            logger.warning(f"Could not cleanly detect PDF type, defaulting to OCR: {e}")

        # Choose Strategy
        if is_scanned:
            logger.debug("PDF determined as scanned. Routing to OCR Strategy.")
            strategy = self.ocr_strategy
        else:
            logger.debug("PDF determined as native. Routing to Native Strategy.")
            strategy = self.native_strategy

        # Execute Strategy
        extracted_text = strategy.extract_text(filepath)
        
        if not extracted_text:
            # Fallback if Native strategy failed for some reason
            if not is_scanned:
                logger.warning("Native extraction yielded no text. Falling back to OCR Strategy.")
                strategy = self.ocr_strategy
                extracted_text = strategy.extract_text(filepath)
                
        return extracted_text
