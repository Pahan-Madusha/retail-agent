from app.handlers.base_handler import BaseHandler
from app.core.models import MessageContext

class FallbackHandler(BaseHandler):
    async def handle(self, message: str, context: MessageContext):
        await self.send_response(
            context.phone_number,
            "I'm sorry, I didn't understand that. You can:\n"
            "- Ask about prices\n"
            "- Request a quotation\n"
            "- Ask a workshop question\n"
            "Or say 'Help' for options."
        )

fallback_handler = FallbackHandler()
