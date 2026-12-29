class House:
    def __init__(self, color, rooms, bathrooms):
        self.color = color
        self.rooms = rooms
        self.bathrooms = bathrooms
    def show_color(self):
        print(f"This house is {self.color}")

    def show_rooms(self):
        print(f"There's {self.rooms} rooms in this house.")

    def show_bathrooms(self):
        print(f"There's {self.bathrooms} bathrooms in this house.")

    def add_room(self):
        self.rooms += 1
        print(f"Now this house has {self.rooms} rooms.")

    def paint_house(self, new_color):
        print(f"Painting the house from {self.color} to {new_color}")

house1 = House("Blue", 4, 3)
house2 = House("Yellow", 6, 4)


print("\nHouse 1:")
house1.show_color()
house1.show_rooms()
house1.show_bathrooms()
house1.add_room()
house1.paint_house("red")

print("\nHouse 2:")
house2.show_color()
house2.show_rooms()
house2.show_bathrooms()
house2.add_room()
