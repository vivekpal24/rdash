from pydantic import BaseModel, Field
from datetime import date
from typing import Optional, List

class LineItem(BaseModel):
    description: str
    quantity: Optional[float] = None
    unit_price: Optional[float] = None
    total: float

class InvoiceModel(BaseModel):
    invoice_number: Optional[str] = Field(default=None, description="The unique identifier for the invoice")
    date: Optional[str] = Field(default=None, description="The date the invoice was issued")
    vendor_name: Optional[str] = Field(default=None, description="The name of the vendor or company")
    total_amount: Optional[float] = Field(default=None, description="The total amount due")
    tax_amount: Optional[float] = Field(default=None, description="Total tax applied")
    line_items: List[LineItem] = Field(default_factory=list, description="List of items billed")
