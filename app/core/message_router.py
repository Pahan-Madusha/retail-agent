import logging
from app.core.models import Intent, MessageContext
from app.core.context_manager import context_manager
from app.core.intent_classifier import intent_classifier
from app.handlers.greeting_handler import GreetingHandler
from app.handlers.faq_handler import FAQHandler
from app.handlers.price_handler import PriceHandler
from app.handlers.quotation_handler import QuotationHandler
from app.handlers.fallback_handler import FallbackHandler
from app.services.whatsapp_service import whatsapp_service

logger = logging.getLogger(__name__)

class MessageRouter:
    def __init__(self):
        self.handlers = {
            Intent.GREETING: GreetingHandler(),
            Intent.FAQ: FAQHandler(),
            Intent.PRICE_INQUIRY: PriceHandler(),
            Intent.QUOTATION_REQUEST: QuotationHandler(),
            Intent.UNKNOWN: FallbackHandler(),
            Intent.CLARIFICATION_REPLY: QuotationHandler()
        }

    async def route_message(self, phone: str, message: str, message_type: str = "text"):
        # Get context
        context = context_manager.get_context(phone)
        context.timestamp = context.timestamp  # This should update on every interaction, done in update_context actually
        context_manager.update_context(context)

        logger.info(f"Routing message from {phone}, type: {message_type}, content: {message}")

        # Check special context states
        if context.awaiting_clarification:
            intent = Intent.CLARIFICATION_REPLY
        elif message_type == "image":
             intent = Intent.QUOTATION_REQUEST
        else:
            intent = intent_classifier.classify(message)
        
        # Dispatch
        handler = self.handlers.get(intent, FallbackHandler())
        
        # If type is image, special method on handler?
        # Cast to specific handler if needed
        if message_type == "image" and isinstance(handler, QuotationHandler):
            await handler.handle_image(message.encode(), context) # message here is maybe ID or URL, for now assuming bytes passed - Wait.
            # In real WhatsApp webhook, message content for image is elaborate.
            # We will assume for this MVP that the controller downloads image and passes bytes or URL.
            # actually message is string usually.
            pass
        else:
            await handler.handle(message, context)
            
        # Update last intent
        context.last_intent = intent
        context_manager.update_context(context)

message_router = MessageRouter()
