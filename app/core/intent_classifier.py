from app.core.models import Intent
from app.services.llm_service import llm_service
from app.config.settings import settings

class IntentClassifier:
    def classify(self, message: str) -> Intent:
        message_lower = message.lower().strip()
        
        # Rule-based
        if message_lower in ["hi", "hello", "hey", "hola"]:
            return Intent.GREETING
        
        if any(w in message_lower for w in ["address", "location", "hours", "open"]):
            return Intent.FAQ
            
        if "price" in message_lower or "cost" in message_lower:
            # Simple check
            return Intent.PRICE_INQUIRY
            
        if "\n" in message or "," in message:
            # Likely a list
            return Intent.QUOTATION_REQUEST
            
        # Fallback to LLM
        return llm_service.classify_intent(message)

intent_classifier = IntentClassifier()
