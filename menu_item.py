class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.set_price(price)

    def rename(self, new_name):
        self.name = new_name

    def set_price(self, new_price):
        if new_price <= 0:
            raise ValueError("Price must be greater than zero.")
        self.price = new_price

    def cost_for(self, quantity):
        return self.price * quantity

    def display(self):
        return f"{self.name} - €{self.price:.2f}"