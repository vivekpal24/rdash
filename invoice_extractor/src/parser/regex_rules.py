import re

# Compiled Regex patterns for performance
class InvoiceRegexRules:
    
    # Matches common invoice number formats e.g., INV-001, Invoice #12345
    INVOICE_NUMBER_PATTERN = re.compile(r"(?i)(?:inv(?:oice)?\s*(?:#|no\.?|num(?:ber)?)?\s*[:-]?\s*)([A-Z0-9-]+)")
    
    # Matches dates in formats like DD/MM/YYYY, YYYY-MM-DD, Month DD, YYYY
    DATE_PATTERN = re.compile(r"(?i)(?:date\s*[:-]?\s*)(\d{1,4}[-/.]\d{1,2}[-/.]\d{1,4}|[A-Z][a-z]+\s+\d{1,2},?\s+\d{4})")
    
    # Matches money amounts (e.g. Total: $1,234.56, Amount Due 500.00)
    TOTAL_AMOUNT_PATTERN = re.compile(r"(?i)(?:total(?:[\s_]*amount)?|amount\s*due|balance\s*due)\s*[:$]?\s*([\d,]+\.\d{2})")
    
    # Tax amounts
    TAX_PATTERN = re.compile(r"(?i)(?:tax|vat|gst|hst)\s*[:$]?\s*([\d,]+\.\d{2})")
