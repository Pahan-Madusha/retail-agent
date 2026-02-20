from app.handlers.base_handler import BaseHandler
from app.core.models import MessageContext
from app.services.product_service import product_service

class PriceHandler(BaseHandler):
    async def handle(self, message: str, context: MessageContext):
        # Extract item from message.
        # This is a simplification. Ideally, LLM extraction here too.
        # But per requirements: "If user asks for single item price: Extract item"
        
        # We'll use product_service.find_product directly on the message for now
        # or implement a simple extraction if the message is complex.
        # Let's assume the message IS the item name for simplicity or contains it prominently.
        
        item_name = message.lower().replace("price", "").replace("cost", "").replace("of", "").strip()
        
        match = product_service.find_product(item_name)
        
        if match:
            name, price = match
            await self.send_response(
                context.phone_number,
                f"The price of *{name}* is ₹{price}."
            )
        else:
            await self.send_response(
                context.phone_number,
                f"Sorry, I couldn't find a product matching '{item_name}'. Please be more specific or send a photo."
            )

price_handler = PriceHandler()
