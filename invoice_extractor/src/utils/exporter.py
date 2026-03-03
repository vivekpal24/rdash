import json
import os
import logging
from src.models.invoice_models import Invoice

logger = logging.getLogger(__name__)

class InvoiceExporter:
    """Handles serializing and saving structured data."""
    
    def __init__(self, output_dir: str):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def export_to_json(self, invoice: Invoice, filename: str) -> str:
        """Exports the parsed InvoiceModel to a structured JSON file."""
        output_path = os.path.join(self.output_dir, filename)
        
        try:
            # Convert Pydantic model to dict, then to JSON
            # exclude_none can be True to keep it cleaner
            json_data = invoice.model_dump_json(indent=4)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(json_data)
                
            logger.info(f"Successfully exported invoice data to {output_path}")
            return output_path
        except Exception as e:
            logger.error(f"Failed to export JSON to {output_path}: {e}")
            raise e
