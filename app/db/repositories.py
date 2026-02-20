from typing import Dict, Optional, List
from datetime import datetime
from app.core.models import MessageContext

class ContextRepository:
    def __init__(self):
        self._contexts: Dict[str, MessageContext] = {}

    def get_context(self, phone_number: str) -> Optional[MessageContext]:
        return self._contexts.get(phone_number)

    def save_context(self, context: MessageContext):
        self._contexts[context.phone_number] = context

    def delete_context(self, phone_number: str):
        if phone_number in self._contexts:
            del self._contexts[phone_number]

    def clear_expired_contexts(self, expiry_minutes: int):
        now = datetime.now()
        expired_keys = [
            phone for phone, ctx in self._contexts.items()
            if (now - ctx.timestamp).total_seconds() > expiry_minutes * 60
        ]
        for key in expired_keys:
            del self._contexts[key]
