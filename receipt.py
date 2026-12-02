
class Receipt:
    """Create and save a receipt for an order."""

    def __init__(self, order):
        self.order = order

    def format_line(self, item, quantity):
        """Format one item and its subtotal."""
        subtotal = item.cost_for(quantity)
        return f"{quantity} x {item.name} - €{subtotal:.2f}"

    def render(self):
        """Build the full receipt as text."""
        lines = ["Restaurant Receipt", "------------------"]

        for item, quantity in self.order.items.items():
            lines.append(self.format_line(item, quantity))

        lines.append(f"Total: €{self.order.total():.2f}")
        return "\n".join(lines)

    def show(self):
        """Display the receipt."""
        print(self.render())

    def save(self, filename):
        """Save the receipt to a text file."""
        with open(filename, "w", encoding="utf-8") as file:
            file.write(self.render() + "\n")
