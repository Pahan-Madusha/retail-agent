from app.handlers.base_handler import BaseHandler
from app.core.models import MessageContext
from app.services.llm_service import llm_service
import os

class FAQHandler(BaseHandler):
    def __init__(self):
        self.knowledge_file = "app/knowledge/shop_knowledge.txt"
        self.knowledge_text = self._load_knowledge()

    def _load_knowledge(self) -> str:
        try:
            with open(self.knowledge_file, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            return "Knowledge base not found."

    async def handle(self, message: str, context: MessageContext):
        answer = llm_service.answer_faq(message, self.knowledge_text)
        
        if answer:
            await self.send_response(context.phone_number, answer)
        else:
            # Fallback if answer is not in knowledge base
            await self.send_response(
                context.phone_number, 
                "I couldn't find an answer to that in our FAQs. Would you like to speak to a human?"
            )

faq_handler = FAQHandler()
