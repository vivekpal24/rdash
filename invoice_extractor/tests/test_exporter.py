import pytest
import os
import json
import tempfile
from datetime import date
from src.utils.json_exporter import JSONExporter
from src.models.invoice_models import Invoice, InvoiceHeader

class TestJSONExporter:

    def test_json_export_creates_file_and_validates_data(self):
        """Test that the exporter creates a file and properly serializes the Invoice model."""
        
        # Setup temporary output directory
        with tempfile.TemporaryDirectory() as temp_dir:
            exporter = JSONExporter(temp_dir)
            
            # Create dummy model
            header = InvoiceHeader(
                invoice_number="INV-TEST",
                invoice_date=date(2024, 1, 1)
            )
            model = Invoice(header=header, total_amount=99.99)
            
            filename = "test_output.json"
            
            # Execute
            output_path = exporter.export(model, filename)
            
            # Verify File Existence
            assert os.path.exists(output_path)
            
            # Verify JSON Content
            with open(output_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
            assert data["header"]["invoice_number"] == "INV-TEST"
            assert data["header"]["invoice_date"] == "2024-01-01"  # ISO Date verified
            assert data["total_amount"] == 99.99
