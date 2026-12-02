
class Order:
    """Track items and quantities in a customer order."""

    def __init__(self):
        self.items = {}

    def add_item(self, item, quantity):
        """Add an item or increase its quantity."""
        if not isinstance(quantity, int) or quantity < 1:
            raise ValueError("Quantity must be a positive whole number.")

        self.items[item] = self.items.get(item, 0) + quantity

    def remove_item(self, item):
        """Remove an item and all its units from the order."""
        return self.items.pop(item, None) is not None

    def total(self):
        """Calculate the total cost of the order."""
        return sum(
            item.cost_for(quantity)
            for item, quantity in self.items.items()
        )

    def show(self):
        """Print each order line and the total."""
        for item, quantity in self.items.items():
            subtotal = item.cost_for(quantity)
            print(f"{quantity} x {item.name} - €{subtotal:.2f}")

        print(f"Total: €{self.total():.2f}")
