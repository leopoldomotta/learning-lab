# multiple inheritance

# Gran Class
class Animal:
    def __init__(self, name):
        self.name = name
    
# parent classes
class Predator(Animal):
    def hunt(self):
        print(f"{self.name} is hunting!")

class Prey(Animal):
    def flee(self):
        print(f"{self.name} is fleeing the predator")

# children classes
class Rabbit(Prey):
    pass

class Tiger(Predator):
    pass

class Dolphin(Predator, Prey):
    pass

rabbit1 = Rabbit("Bunny")
tiger1 = Tiger("Tigger")
dolphin1 = Dolphin("Winter")

rabbit1.flee()
tiger1.hunt()
dolphin1.hunt() 