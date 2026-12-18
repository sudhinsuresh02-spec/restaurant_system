"""Order class for the restaurant system."""

from menu import Menu


class Order:
    """One order for one table: which dishes and how many."""

    def __init__(self, order_id, table_number):
        """Start a new, empty order."""
        self.order_id = order_id
        self.table_number = table_number
        self.items = {}

    def __str__(self):
        """Show the order number, table and every dish with its amount."""
        text = "Order " + str(self.order_id) + " for table " + str(self.table_number) + ":\n"
        for dish in self.items:
            text = text + dish + " x " + str(self.items[dish]) + "\n"
        return text

    def add_dish(self, name, quantity):
        """Add a dish to the order, or increase how many."""
        if quantity <= 0:
            raise ValueError("quantity must be at least 1")
        if name in self.items:
            self.items[name] = self.items[name] + quantity
        else:
            self.items[name] = quantity

    def calculate_total(self, menu):
        """Add up price * quantity for every dish in the order."""
        total = 0
        for dish in self.items:
            total = total + menu.get_price(dish) * self.items[dish]
        return total

    def save_to_file(self, filename):
        """Add this order to a text file, one dish per line."""
        with open(filename, "a") as file:
            for dish in self.items:
                file.write(
                    str(self.order_id) + "," + str(self.table_number) + "," + dish + "," + str(self.items[dish]) + "\n")


if __name__ == "__main__":
    o = Order(1, 5)
    o.add_dish("Pizza", 3)
    o.add_dish("Soup", 1)
    m = Menu()
    m.add_item("Pizza", 12.0)
    m.add_item("Soup", 6.5)
    print(o.calculate_total(m))
    print(o)
    o.save_to_file("orders.txt")