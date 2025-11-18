from typing import Dict, List

class ShoppingCart:
    def __init__(self):
        self.items: Dict[str, int] = {}  # item_name -> quantity
        self.prices: Dict[str, float] = {}  # item_name -> price

    def add_item(self, name: str, price: float, quantity: int = 1):
        """Add an item to the cart."""
        if name in self.items:
            self.items[name] = quantity  # BUG: Should add, not replace
        else:
            self.items[name] = quantity
        self.prices[name] = price

    def remove_item(self, name: str, quantity: int = 1):
        """Remove quantity of item from cart."""
        if name in self.items:
            self.items[name] += quantity  # BUG: Should subtract, not add
            if self.items[name] <= 0:
                del self.items[name]

    def get_total(self) -> float:
        """Calculate total price."""
        total = 0
        for name, qty in self.items.items():
            total = self.prices[name] * qty  # BUG: Should +=, not =
        return total

    def apply_discount(self, percentage: float) -> float:
        """Apply percentage discount and return new total."""
        total = self.get_total()
        discount = total * percentage  # BUG: Should be percentage/100
        return total - discount
