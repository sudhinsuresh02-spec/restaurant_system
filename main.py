"""Main program: the menu the restaurant staff use."""

from table import Table
from menu import Menu
from order import Order
from payment import Payment

tables = [Table(1, 2), Table(2, 4), Table(3, 4), Table(4, 6)]
menu = Menu()
orders = []

try:
    menu.load_from_file("menu.txt")
except FileNotFoundError:
    print("No menu file found, starting with an empty menu.")


def show_options():
    """Print the choices for the user."""
    print("\n--- Restaurant System ---")
    print("1. Show tables")
    print("2. Seat guests")
    print("3. Show menu")
    print("4. Take an order")
    print("5. Pay a bill")
    print("6. Save and exit")


while True:
    show_options()
    choice = input("Choose 1-6: ").strip()
    if choice == "1":
        for table in tables:
            print(table)
    elif choice == "2":
        try:
            number = int(input("Table number: "))
            guests = int(input("How many guests: "))
            tables[number - 1].seat_guests(guests)
            print("Guests seated.")
        except ValueError as error:
            print("Error:", error)
        except IndexError:
            print("That table does not exist.")
    elif choice == "4":
        try:
            number = int(input("Table number: "))
            order = Order(len(orders) + 1, number)
            while True:
                dish = input("Dish name (press Enter to finish): ").strip()
                if dish == "":
                    break
                if dish not in menu.items:
                    print("Sorry, that dish is not on the menu.")
                else:
                    quantity = int(input("How many: "))
                    order.add_dish(dish, quantity)
            orders.append(order)
            order.save_to_file("orders.txt")
            print(order)
        except ValueError as error:
            print("Error:", error)
    elif choice == "5":
        try:
            order_id = int(input("Order number: "))
            order = orders[order_id - 1]
            method = input("Cash or card: ").strip().lower()
            payment = Payment(order, menu, method)
            print("Total to pay:", payment.total)
            people = int(input("Split between how many people: "))
            print("Each person pays:", payment.split_bill(people))
            amount = float(input("Amount paid: "))
            payment.pay(amount)
            payment.print_receipt("receipt.txt")
            tables[order.table_number - 1].free_table()
        except ValueError as error:
            print("Error:", error)
        except IndexError:
            print("That order does not exist.")
    elif choice == "3":
        print(menu)
    elif choice == "6":
        menu.save_to_file("menu.txt")
        print("Goodbye!")
        break
    else:
        print("Please choose a number from 1 to 6.")
