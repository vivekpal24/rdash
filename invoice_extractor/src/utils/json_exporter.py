import json
import os
import logging
import tempfile
import shutil
from src.models.invoice_models import Invoice

logger = logging.getLogger(__name__)

class JSONExporter:
    """Handles serializing and saving Invoice models to formatted JSON securely."""
    
    def __init__(self, output_dir: str):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def export(self, invoice: Invoice, filename: str) -> str:
        """
        Exports the parsed Invoice to a structured, pretty-printed JSON file.
        Uses a temporary file for atomic write to prevent corruption on crash.
        """
        final_path = os.path.join(self.output_dir, filename)
        
        try:
            # We use Pydantic's model_dump_json for reliable serialization,
            # respecting numeric types and parsing dates via configured encoders.
            json_data = invoice.model_dump_json(indent=4, exclude_none=True)
            
            # Safe write: atomic write using a temporary file
            fd, temp_path = tempfile.mkstemp(dir=self.output_dir, text=True)
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                f.write(json_data)
                
            # Replace the target file atomically
            shutil.move(temp_path, final_path)
                
            logger.info(f"Successfully exported invoice JSON to {final_path}")
            return final_path
        except Exception as e:
            logger.error(f"Failed to safely export JSON to {final_path}: {e}")
            raise e
