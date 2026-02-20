from typing import List, Optional
from app.core.models import QuotationItem

class ProductService:
    def __init__(self):
        # In-memory product list for now.
        # Format: { "normalized_name": price }
        self.products = {
            "socket": 150.0,
            "switch": 75.0,
            "wire 1.5mm": 1200.0,
            "wire 2.5mm": 2000.0,
            "led bulb 9w": 120.0,
            "fan regulator": 250.0
        }

    def find_product(self, query: str) -> Optional[tuple[str, float]]:
        """
        Find a product by name using basic fuzzy matching (contains/exact).
        Returns (name, price) or None.
        """
        query_lower = query.lower().strip()
        
        # Exact match
        if query_lower in self.products:
            return query_lower, self.products[query_lower]
        
        # substring match
        for name, price in self.products.items():
            if query_lower in name or name in query_lower:
                return name, price
                
        return None

    def enrich_items(self, items: List[QuotationItem]) -> List[QuotationItem]:
        """
        Fill in unit prices for items.
        """
        for item in items:
            match = self.find_product(item.name)
            if match:
                item.name = match[0]
                item.unit_price = match[1]
                if item.quantity:
                    item.total_price = item.quantity * item.unit_price
        return items

product_service = ProductService()
