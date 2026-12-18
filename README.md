# Restaurant Management System

A simple Python program for a small restaurant. Staff can manage tables, show the menu, take orders and take payments. I made it for the B100 Introduction to Computer Programming with Python assessment at Gisma University.

## How to run

1. Install Python 3 (I used Python 3.14).
2. Download or clone this repository.
3. Open a terminal in the project folder and run:

```
python main.py
```

No extra libraries are needed.

## Example

```
--- Restaurant System ---
1. Show tables
2. Seat guests
3. Show menu
4. Take an order
5. Pay a bill
6. Save and exit
Choose 1-6: 4
Table number: 2
Dish name (press Enter to finish): Pizza
How many: 2
```

## Files

| File | What it does |
|------|--------------|
| `main.py` | Starts the program and shows the options menu |
| `table.py` | `Table` class: seat guests, free a table, reservations |
| `menu.py` | `Menu` class: add, remove and price dishes, save and load the menu |
| `order.py` | `Order` class: add dishes, work out the total, save orders |
| `payment.py` | `Payment` class: pay, change, split the bill, print a receipt |
| `menu.txt` | The menu, loaded when the program starts |

## Features

- Four classes, each with its own methods
- Menu and orders saved in text files
- Error handling for wrong input, missing files and splitting a bill between 0 people