import pytest
from unittest.mock import MagicMock, patch
from src.services.text_extraction_service import TextExtractionService, NativePDFExtractionStrategy, OCRExtractionStrategy

class TestTextExtractionService:

    @patch('src.services.text_extraction_service.PDFReader')
    def test_native_pdf_extraction(self, mock_pdf_reader):
        """Test that native strategy is used when PDF is NOT scanned."""
        # Setup mock behavior
        mock_instance = mock_pdf_reader.return_value.__enter__.return_value
        mock_instance.is_scanned_pdf.return_value = False
        
        service = TextExtractionService()
        
        # Mock the underlying strategies
        service.native_strategy = MagicMock(spec=NativePDFExtractionStrategy)
        service.native_strategy.extract_text.return_value = "Mocked Native Text"
        
        service.ocr_strategy = MagicMock(spec=OCRExtractionStrategy)
        
        # Execute
        result = service.process_file("dummy.pdf")
        
        # Verify
        assert result == "Mocked Native Text"
        service.native_strategy.extract_text.assert_called_once_with("dummy.pdf")
        service.ocr_strategy.extract_text.assert_not_called()

    @patch('src.services.text_extraction_service.PDFReader')
    def test_ocr_fallback_extraction(self, mock_pdf_reader):
        """Test that OCR strategy is used when PDF IS scanned."""
        # Setup mock behavior
        mock_instance = mock_pdf_reader.return_value.__enter__.return_value
        mock_instance.is_scanned_pdf.return_value = True
        
        service = TextExtractionService()
        
        # Mock the underlying strategies
        service.native_strategy = MagicMock(spec=NativePDFExtractionStrategy)
        service.ocr_strategy = MagicMock(spec=OCRExtractionStrategy)
        service.ocr_strategy.extract_text.return_value = "Mocked OCR Text"
        
        # Execute
        result = service.process_file("dummy_scan.pdf")
        
        # Verify
        assert result == "Mocked OCR Text"
        service.ocr_strategy.extract_text.assert_called_once_with("dummy_scan.pdf")
        service.native_strategy.extract_text.assert_not_called()
