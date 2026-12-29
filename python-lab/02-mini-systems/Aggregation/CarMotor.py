class Motor:
    def __init__(self, brand, engine_power):
        self.brand = brand
        self.engine_power = engine_power

class Car:
    def __init__(self):
        self.motors = []

    def add_motor(self, motor):
        self.motors.append(motor)

    def show(self):
        for c in self.motors:
            print(f"Brand: {c.brand} - {c.engine_power} horsepower ")

# Motors
v6_motor = Motor("Volkswagem", 300)
v8_motor = Motor("Ferrari", 650)
v12_motor = Motor("Lamborghini", 950)

# Cars
Voyage = Car()
Voyage.add_motor(v6_motor)

F40 = Car()
F40.add_motor(v8_motor)

Diablo = Car()
Diablo.add_motor(v12_motor)

# Showcase
Voyage.show()
F40.show()
Diablo.show()