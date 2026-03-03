import logging
import os
from src.services.text_extraction_service import TextExtractionService
from src.parser.invoice_parser import InvoiceParserEngine
from src.utils.json_exporter import JSONExporter

logger = logging.getLogger(__name__)

class InvoicePipeline:
    """Orchestrates the entire PDF -> OCR -> Parse -> JSON workflow."""
    
    def __init__(self):
        # Read env variables for output dir, fallback if missing
        self.output_dir = os.getenv("OUTPUT_DIR", "data/output")
        self.extraction_service = TextExtractionService()
        self.exporter = JSONExporter(self.output_dir)

    def process(self, filepath: str) -> str | None:
        """Processes a single invoice file and returns path to saved JSON."""
        logger.info(f"--- Starting pipeline for {filepath} ---")
        
        basename = os.path.basename(filepath)
        filename_wo_ext = os.path.splitext(basename)[0]
        json_filename = f"{filename_wo_ext}.json"
        
        try:
            raw_text = None
            
            # Step 1: Read PDF and intelligently extract text via Service
            raw_text = self.extraction_service.process_file(filepath)
                    
            if not raw_text:
                logger.error("Failed to extract any text from the document.")
                return None

            # Step 2: Parse raw text natively using advanced engine
            parser_engine = InvoiceParserEngine(raw_text)
            invoice_model = parser_engine.parse()
            
            # Step 3: Export to JSON using the reliable JSONExporter
            output_path = self.exporter.export(invoice_model, json_filename)
            
            logger.info("--- Pipeline completed successfully ---")
            return output_path
            
        except Exception as e:
            logger.error(f"Pipeline failed for {filepath}: {e}")
            return None
