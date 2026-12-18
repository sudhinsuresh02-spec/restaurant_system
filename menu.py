"""Menu class for the restaurant system."""


class Menu:
    """The restaurant menu: dish names and their prices."""

    def __init__(self):
        """Set up an empty menu."""
        self.items = {}

    def __str__(self):
        """Show all dishes and prices, one per line."""
        text = "Menu:\n"
        for name in self.items:
            text = text + name + " - " + str(self.items[name]) + " euro\n"
        return text

    def add_item(self, name, price):
        """Add a dish to the menu, or update its price."""
        self.items[name] = price

    def remove_item(self, name):
        """Remove a dish from the menu."""
        if name not in self.items:
            raise ValueError("Item not found in menu.")
        del self.items[name]

    def get_price(self, name):
        """Return the price of one dish."""
        if name not in self.items:
            raise ValueError("sorry, this dish is not in the menu")
        return self.items[name]

    def save_to_file(self, filename):
        """Save the menu into a text file, one dish per line."""
        with open(filename, "w") as file:
            for name in self.items:
                file.write(name + "," + str(self.items[name]) + "\n")

    def load_from_file(self, filename):
        """Read the menu back from a text file."""
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                self.items[parts[0]] = float(parts[1])


if __name__ == "__main__":
    # Quick test
    m = Menu()
    m.add_item("Pizza", 12.0)
    m.add_item("Soup", 6.5)
    print(m.get_price("Pizza"))
    m.remove_item("Soup")
    print(m.items)
    print(m)
    m.save_to_file("menu_test.txt")
    m2 = Menu()
    m2.load_from_file("menu_test.txt")
    print(m2)
