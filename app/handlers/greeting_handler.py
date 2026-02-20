from app.handlers.base_handler import BaseHandler
from app.core.models import MessageContext

class GreetingHandler(BaseHandler):
    async def handle(self, message: str, context: MessageContext):
        await self.send_response(
            context.phone_number,
            "Hello! Welcome to our shop. I can help with:\n\n"
            "- Product prices\n"
            "- Quotations (send me a list or photo)\n"
            "- FAQs (location, hours)\n\n"
            "How can I assist you today?"
        )
