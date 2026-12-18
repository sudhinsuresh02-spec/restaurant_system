"""Table class for the restaurant system."""


class Table:
    """A table in the restaurant."""

    def __init__(self, table_number, seats):
        """set up a new table."""
        self.table_number = table_number
        self.seats = seats
        self.is_occupied = False
        self.reserved_name = None

    def __str__(self):
        """Return the table as text, e.g. 'Table 3 (4 seats) - free'."""
        if self.is_occupied:
            status = "taken"
        elif self.reserved_name is not None:
            status = "reserved for " + self.reserved_name
        else:
            status = "free"
        return "Table " + str(self.table_number) + " (seats: " + str(self.seats) + ") - " + status

    def seat_guests(self, number_of_guests):
        """Seat a group at this table."""
        if self.is_occupied:
            raise ValueError("sorry, table already occupied")
        if number_of_guests > self.seats:
            raise ValueError("sorry, the group is too big for this table")
        self.is_occupied = True

    def free_table(self):
        """Mark the table as free when guests leave."""
        self.is_occupied = False
        self.reserved_name = None

    def reserve_guest(self, name):
        """Reserve this table for a guest."""
        if self.is_occupied:
            raise ValueError("sorry, table already occupied by guest")
        if self.reserved_name is not None:
            raise ValueError("sorry, this table is already reserved")
        self.reserved_name = name

    def cancel_reservation(self):
        """Cancel this table for a guest."""
        self.reserved_name = None


if __name__ == "__main__":
    t = Table(3, 4)
    print(t)
    t.reserve_guest("sudhin")
    print(t)
    t.cancel_reservation()
    print(t)
