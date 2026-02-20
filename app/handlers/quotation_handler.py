from typing import List
from app.handlers.base_handler import BaseHandler
from app.core.models import MessageContext, QuotationItem
from app.services.llm_service import llm_service
from app.services.quotation_service import quotation_service
from app.services.ocr_service import ocr_service
from app.core.context_manager import context_manager

class QuotationHandler(BaseHandler):
    async def handle(self, message: str, context: MessageContext):
        # Check if context has pending items (awaiting clarification)
        # Or if message is new quotation request

        # If awaiting clarification
        if context.awaiting_clarification:
            return await self.handle_clarification(message, context)

        # New request or additional items
        items = llm_service.extract_items(message)
        
        # Merge with existing pending items if any (though usually context is cleared on done)
        existing_items = context.pending_items or []
        all_items = existing_items + items
        
        return await self.process_items(all_items, context)

    async def handle_image(self, image_bytes: bytes, context: MessageContext):
        # OCR
        text = ocr_service.extract_text(image_bytes)
        await self.send_response(context.phone_number, "I've received your image. Processing items...")
        
        # Extract items
        items = llm_service.extract_items(text)
        return await self.process_items(items, context)

    async def process_items(self, items: List[QuotationItem], context: MessageContext):
        if not items:
             await self.send_response(context.phone_number, "I couldn't identify any items. Please try again.")
             return

        # Check for missing quantities
        incomplete_items = [item for item in items if item.quantity is None]
        
        if incomplete_items:
            # Save state
            context.pending_items = items
            context.awaiting_clarification = True
            context_manager.update_context(context)
            
            missing_names = ", ".join([item.name for item in incomplete_items])
            await self.send_response(
                context.phone_number, 
                f"I found these items but need quantities for: {missing_names}. Please specify."
            )
        else:
            # All good, generate quotation
            quotation = quotation_service.create_quotation(items)
            summary = quotation_service.generate_summary(quotation)
            
            await self.send_response(context.phone_number, summary)
            
            # Clear context if done
            context.pending_items = []
            context.awaiting_clarification = False
            context_manager.update_context(context)

    async def handle_clarification(self, message: str, context: MessageContext):
        # Simple logic: assume message contains quantities or corrections.
        # Rerun extraction on this message + pending items context?
        # Or just extract from new message and merge.
        
        new_items = llm_service.extract_items(message)
        
        # Update pending items with new info.
        # Basic merge logic: if name matches, update quantity.
        for pending in context.pending_items:
            for new_item in new_items:
                # Fuzzy name match or exact?
                # Simplification: if new item has quantity, use it.
                if new_item.quantity is not None:
                     # If names are similar or user just said "5 sockets", we might need context.
                     # But for now, let's assume valid extraction or user specified "5 sockets"
                     if new_item.name and (new_item.name in pending.name or pending.name in new_item.name):
                         pending.quantity = new_item.quantity

        # Re-check
        await self.process_items(context.pending_items, context)

quotation_handler = QuotationHandler()
