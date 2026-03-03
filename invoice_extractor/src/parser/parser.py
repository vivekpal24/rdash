import logging
from typing import Optional
from src.models.invoice_models import Invoice, InvoiceHeader
from src.parser.regex_rules import InvoiceRegexRules
from datetime import datetime

logger = logging.getLogger(__name__)

class InvoiceParser:
    """Takes raw extracted text and converts it into structured Invoice."""

    def __init__(self, raw_text: str):
        self.raw_text = raw_text

    def parse(self) -> Invoice:
        """Executes the extraction workflow and validates via Pydantic."""
        logger.info("Starting text parsing to structured model.")
        
        invoice_number = self._extract_invoice_number()
        date_str = self._extract_date()
        
        # Convert string date to actual datetime.date object
        invoice_date = None
        if date_str:
            try:
                # Naive attempt to parse standard YYYY-MM-DD for now
                # More robust date parsing using dateutil would be ideal here
                from dateutil import parser as date_parser
                invoice_date = date_parser.parse(date_str).date()
            except Exception as e:
                logger.warning(f"Could not parse date string '{date_str}': {e}")
        
        total_amount = self._extract_amount(InvoiceRegexRules.TOTAL_AMOUNT_PATTERN)
        tax_amount = self._extract_amount(InvoiceRegexRules.TAX_PATTERN)

        header = InvoiceHeader(
            invoice_number=invoice_number,
            invoice_date=invoice_date
        )

        model = Invoice(
            header=header,
            total_amount=total_amount,
            tax_amount=tax_amount
        )
        
        logger.info(f"Successfully parsed invoice: {invoice_number}")
        return model

    def _extract_invoice_number(self) -> Optional[str]:
        match = InvoiceRegexRules.INVOICE_NUMBER_PATTERN.search(self.raw_text)
        if match:
            return match.group(1).strip()
        return None

    def _extract_date(self) -> Optional[str]:
        match = InvoiceRegexRules.DATE_PATTERN.search(self.raw_text)
        if match:
            return match.group(1).strip()
        return None

    def _extract_amount(self, pattern) -> Optional[float]:
        match = pattern.search(self.raw_text)
        if match:
            try:
                # Remove commas from thousands separators
                clean_num = match.group(1).replace(",", "")
                return float(clean_num)
            except ValueError:
                logger.warning(f"Could not convert amount string '{match.group(1)}' to float.")
                return None
        return None
