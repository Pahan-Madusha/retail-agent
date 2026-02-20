from abc import ABC, abstractmethod
from app.core.models import MessageContext
from app.services.whatsapp_service import whatsapp_service
from app.services.llm_service import llm_service

class BaseHandler(ABC):
    @abstractmethod
    def handle(self, message: str, context: MessageContext) -> None:
        pass
    
    async def send_response(self, phone: str, text: str):
        await whatsapp_service.send_text(phone, text)

    async def send_document(self, phone: str, url: str, filename: str):
        # Implementation in WhatsAppService needed for document
        pass
