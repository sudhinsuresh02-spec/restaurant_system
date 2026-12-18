"""Payment class for the restaurant system."""

from order import Order
from menu import Menu


class Payment:
    """The payment for one order."""

    def __init__(self, order, menu, method):
        """Start a payment. Nothing is paid yet."""
        if method != "cash" and method != "card":
            raise ValueError("method must be cash or card")
        self.order = order
        self.method = method
        self.total = order.calculate_total(menu)
        self.amount_paid = 0

    def __str__(self):
        """Show the total, how it is paid and how much is paid."""
        return "Total: " + str(self.total) + " | Method: " + self.method + " | Paid: " + str(self.amount_paid)

    def pay(self, amount):
        """Record money paid by the customer."""
        if amount <= 0:
            raise ValueError("amount must be more than 0")
        self.amount_paid = self.amount_paid + amount

    def get_change(self):
        """Return how much money to give back."""
        return self.amount_paid - self.total

    def split_bill(self, number_of_people):
        """Share the total equally between a group of people."""
        try:
            share = self.total / number_of_people
            return share
        except ZeroDivisionError:
            print("Number of people cannot be 0.")
            return 0

    def print_receipt(self, filename):
        """Print the receipt and save it to a text file."""
        text = str(self.order) + str(self) + " | Change: " + str(self.get_change())
        print(text)
        with open(filename, "w") as file:
            file.write(text)


if __name__ == "__main__":
    o = Order(1, 5)
    o.add_dish("Pizza", 3)
    o.add_dish("Soup", 1)
    m = Menu()
    m.add_item("Pizza", 12.0)
    m.add_item("Soup", 6.5)
    p = Payment(o, m, "card")
    p.pay(50)
    print(p.split_bill(2))
    print(p.split_bill(0))
    p.print_receipt("receipt.txt")
