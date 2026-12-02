# Restaurant Ordering System

A Python program for a small restaurant. It displays the menu,
lets the user build an order, and saves the receipt to a text file.

## How to run

You need Python 3. No extra packages are required.

Open a terminal in the project folder and run:

```bash
python3 main.py
```

## Example

Choose `2` to add an item. Enter `Coffee` and a quantity of `2`.
Then choose `4` to save the receipt. The total is €5.00, and the
program saves the latest receipt as `receipt.txt`.

The program shows an error message if the item is unknown
or the quantity is not a positive whole number.

## Project files

- `main.py` runs the interactive menu.
- `menu_item.py` represents a product and calculates its cost.
- `menu.py` stores the products and looks them up by name.
- `order.py` tracks quantities and calculates the order total.
- `receipt.py` formats and saves the receipt.
