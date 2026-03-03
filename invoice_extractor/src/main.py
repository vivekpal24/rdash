import logging
import os
import sys
import argparse

# Ensure the root project directory is in the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.config.logger import setup_logging
from src.services.pipeline import InvoicePipeline

def main():
    parser = argparse.ArgumentParser(description="OCR Invoice Data Extraction System")
    parser.add_argument("--input", "-i", type=str, help="Path to a specific PDF invoice to process", default=None)
    args = parser.parse_args()

    setup_logging()
    logger = logging.getLogger(__name__)
    logger.info("Starting OCR Invoice Data Extraction System")
    
    # Initialize pipeline
    pipeline = InvoicePipeline()
    
    if args.input:
        if not os.path.exists(args.input):
            logger.error(f"Provided input file does not exist: {args.input}")
            return
            
        logger.info(f"Processing specific input file via CLI: {args.input}")
        pipeline.process(args.input)
    else:
        # Batch processing default behavior
        input_dir = os.getenv("INPUT_DIR", "data/input")
        if not os.path.exists(input_dir):
            logger.warning(f"Input directory not found. Creating {input_dir}")
            os.makedirs(input_dir)
            
        files_processed = 0
        for file in os.listdir(input_dir):
            if file.lower().endswith(".pdf"):
                filepath = os.path.join(input_dir, file)
                logger.info(f"Found input file: {file}")
                # Run extraction
                pipeline.process(filepath)
                files_processed += 1
                
        if files_processed == 0:
            logger.info(f"No PDF files found in {input_dir}. Use --input <file> or drop PDFs there and rerun.")
        
    logger.info("System shutting down")

if __name__ == "__main__":
    main()
