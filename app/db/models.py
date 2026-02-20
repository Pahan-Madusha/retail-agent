from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel

# For now, using Pydantic models as DB schema placeholders.
# In a real app with SQLModel or SQLAlchemy, these would be table definitions.

class DBConversationContext(BaseModel):
    phone_number: str
    last_intent: Optional[str] = None
    state: str = "IDLE"
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

class DBQuotation(BaseModel):
    id: str
    phone_number: str
    items: List[dict]
    total_amount: float
    created_at: datetime = datetime.now()
