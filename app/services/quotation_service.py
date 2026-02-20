from app.core.models import Quotation, QuotationItem
from app.services.product_service import product_service

class QuotationService:
    def create_quotation(self, items: list[QuotationItem]) -> Quotation:
        enriched_items = product_service.enrich_items(items)
        
        # Calculate totals
        total_amount = sum(
            item.quantity * item.unit_price 
            for item in enriched_items 
            if item.quantity and item.unit_price
        )
        
        return Quotation(items=enriched_items, total_amount=total_amount)

    def generate_summary(self, quotation: Quotation) -> str:
        lines = ["*Quotation Summary*", ""]
        for item in quotation.items:
            if item.unit_price:
                line = f"- {item.name}: {item.quantity} x {item.unit_price} = {item.total_price}"
            else:
                line = f"- {item.name}: Unknown price"
            lines.append(line)
            
        lines.append("")
        lines.append(f"*Total: {quotation.total_amount:.2f}*")
        
        return "\n".join(lines)

quotation_service = QuotationService()
