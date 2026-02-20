from datetime import datetime, timedelta
from app.core.models import MessageContext
from app.db.repositories import ContextRepository
from app.config.settings import settings

class ContextManager:
    def __init__(self, repo: ContextRepository):
        self.repo = repo
        self.expiry_minutes = settings.CONTEXT_EXPIRY_MINUTES

    def get_context(self, phone_number: str) -> MessageContext:
        context = self.repo.get_context(phone_number)
        
        # Check expiry
        if context:
            if datetime.now() - context.timestamp > timedelta(minutes=self.expiry_minutes):
                self.repo.delete_context(phone_number)
                context = None
        
        if not context:
            context = MessageContext(phone_number=phone_number)
            self.repo.save_context(context)
            
        return context

    def update_context(self, context: MessageContext):
        context.timestamp = datetime.now()
        self.repo.save_context(context)

    def clear_context(self, phone_number: str):
        self.repo.delete_context(phone_number)

context_manager = ContextManager(repo=ContextRepository())
