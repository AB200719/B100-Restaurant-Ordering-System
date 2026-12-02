from menu import Menu
from menu_item import MenuItem
from order import Order
from receipt import Receipt


def run_restaurant(menu):
    """Let the user build an order and save its receipt."""
    current_order = Order()

    while True:
        print("\n1. Show menu")
        print("2. Add item to order")
        print("3. Show order")
        print("4. Save receipt and finish")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            menu.show()

        elif choice == "2":
            name = input("Item name: ")
            item = menu.find_item(name)

            if item is None:
                print("Item not found.")
                continue

            try:
                quantity = int(input("Quantity: "))
                current_order.add_item(item, quantity)
            except ValueError:
                print("Enter a positive whole number for the quantity.")
            else:
                print(f"Added {quantity} x {item.name}.")

        elif choice == "3":
            current_order.show()

        elif choice == "4":
            if not current_order.items:
                print("Add an item before saving the receipt.")
                continue

            receipt = Receipt(current_order)
            try:
                receipt.save("receipt.txt")
            except OSError as error:
                print(f"Could not save the receipt: {error}")
            else:
                receipt.show()
                print("Receipt saved to receipt.txt.")
                break

        elif choice == "0":
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    menu = Menu()
    menu.add_item(MenuItem("Coffee", 2.50))
    menu.add_item(MenuItem("Burger", 6.00))
    menu.add_item(MenuItem("Pizza", 8.50))
    run_restaurant(menu)
