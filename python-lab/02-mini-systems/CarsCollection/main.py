class Car:
    def __init__(self, color, year, seats, restriction):
        self.color = color
        self.year = year
        self.seats = seats
        self.restriction = restriction

    def show_info(self):
        print(f"Color: {self.color}.\nYear: {self.year}.\nSeats: {self.seats}.\nRestriction: {self.restriction}.")

    def block(self):
        if not self.restriction:
            self.restriction = True
            print("Blocked. Now this car has restriction")
        else:
            print("Its already blocked.")

    def unblock(self):
        if self.restriction:
            self.restriction = False
            print("Now its unblocked.")
        else:
            print("Its already unblocked")


car1 = Car("Blue", 2002, 4, True)

print("\nCar 1: ")
car1.show_info()
car1.block()
car1.show_info()