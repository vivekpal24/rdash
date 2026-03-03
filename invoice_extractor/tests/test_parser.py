import pytest
from datetime import date
from src.parser.invoice_parser import InvoiceParserEngine

class TestInvoiceParserEngine:

    @pytest.fixture
    def sample_invoice_text(self):
        return """
        Widget Corp
        123 Industry Way
        Industrial City, IN 12345
        
        BILL TO:
        Acme Corp
        456 Business Rd
        Metropolis, NY 54321
        
        Invoice # INV-10025
        Date: 2023-10-25
        Delivery Note: DNOTE-999

        Description         QTY    Unit Price    Total
        Super Widget        100    15.50         1550.00
        Mega Widget         50     20.00         1000.00
        
        Subtotal: 2550.00
        Tax: 127.50
        Total Due: $2677.50
        """

    def test_header_extraction(self, sample_invoice_text):
        """Test if the parser correctly extracts core header fields."""
        parser = InvoiceParserEngine(sample_invoice_text)
        invoice = parser.parse()
        
        assert invoice.header.invoice_number == "INV-10025"
        assert invoice.header.invoice_date == date(2023, 10, 25)
        assert invoice.header.delivery_note == "DNOTE-999"

    def test_totals_extraction(self, sample_invoice_text):
        """Test if the parser correctly extracts monetary totals."""
        parser = InvoiceParserEngine(sample_invoice_text)
        invoice = parser.parse()
        
        assert invoice.total_amount == 2677.50
        assert invoice.tax_amount == 127.50

    def test_line_items_extraction(self, sample_invoice_text):
        """Test if the parser correctly identifies and maps table rows."""
        parser = InvoiceParserEngine(sample_invoice_text)
        invoice = parser.parse()
        
        assert len(invoice.line_items) == 2
        
        first_item = invoice.line_items[0]
        assert first_item.description == "Super Widget"
        assert first_item.quantity == 100.0
        assert first_item.unit_price == 15.50
        assert first_item.amount == 1550.00
        
        second_item = invoice.line_items[1]
        assert second_item.description == "Mega Widget"
        assert second_item.quantity == 50.0
        assert second_item.unit_price == 20.00
        assert second_item.amount == 1000.00

    def test_place_of_supply_heuristic(self, sample_invoice_text):
        """Test heuristic vendor/customer extraction."""
        parser = InvoiceParserEngine(sample_invoice_text)
        invoice = parser.parse()
        
        # Vendor heuristic takes line 1
        assert invoice.place_of_supply.vendor_name == "Widget Corp"
        # Customer heuristic takes line after 'BILL TO'
        assert invoice.place_of_supply.customer_name == "Acme Corp"
