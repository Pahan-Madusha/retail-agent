from datetime import datetime
from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel

class Intent(str, Enum):
    GREETING = "GREETING"
    FAQ = "FAQ"
    PRICE_INQUIRY = "PRICE_INQUIRY"
    QUOTATION_REQUEST = "QUOTATION_REQUEST"
    CLARIFICATION_REPLY = "CLARIFICATION_REPLY"
    UNKNOWN = "UNKNOWN"

class QuotationItem(BaseModel):
    name: str
    quantity: Optional[int] = None
    unit_price: Optional[float] = None
    total_price: Optional[float] = None

class Quotation(BaseModel):
    items: List[QuotationItem] = []
    total_amount: float = 0.0
    created_at: datetime = datetime.now()

class MessageContext(BaseModel):
    phone_number: str
    last_intent: Optional[Intent] = None
    pending_items: List[QuotationItem] = []
    awaiting_clarification: bool = False
    timestamp: datetime = datetime.now()
    metadata: Dict[str, Any] = {}
