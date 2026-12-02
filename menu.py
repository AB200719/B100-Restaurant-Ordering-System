class Menu:
    def __init__(self):
        self.items = {}

    def add_item(self, item):
        key = item.name.strip().lower()
        if key in self.items:
            raise ValueError("This item is already on the menu.")
        self.items[key] = item

    def find_item(self, name):
        return self.items.get(name.strip().lower())

    def remove_item(self, name):
        return self.items.pop(name.strip().lower(), None) is not None

    def show(self):
        for item in self.items.values():
            print(item.display())