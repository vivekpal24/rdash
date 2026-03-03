from pydantic import BaseModel, Field
from datetime import date
from typing import Optional, List

class PlaceOfSupply(BaseModel):
    state: str = Field(default="", description="The state of supply")
    code: str = Field(default="", description="The jurisdiction code")

class InvoiceHeader(BaseModel):
    invoice_number: str = Field(default="", description="The unique identifier for the invoice")
    invoice_date: str = Field(default="", description="The date the invoice was issued (YYYY-MM-DD)")
    delivery_note: str = Field(default="", description="Delivery note or tracking information")
    place_of_supply: PlaceOfSupply = Field(default_factory=PlaceOfSupply)

class LineItem(BaseModel):
    item_number: int = Field(default=0, description="Sequential item number")
    description: str = Field(default="", description="Description of the product or service")
    uom: str = Field(default="", description="Unit of Measure")
    quantity: float = Field(default=0.0, description="The number of units")
    unit_price: float = Field(default=0.00, description="Price per single unit")
    gst_rate: int = Field(default=0, description="Tax rate applied to this specific item")
    amount: float = Field(default=0.00, description="Total amount for this line item")

class Invoice(BaseModel):
    invoice_header: InvoiceHeader = Field(default_factory=InvoiceHeader)
    line_items: List[LineItem] = Field(default_factory=list)
    
    class Config:
        json_encoders = {
            date: lambda v: v.isoformat()
        }
