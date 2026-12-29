class Animal:
    def __init__(self, name, family, specie):
        self.name = name
        self.family = family
        self.specie = specie
    def show_info(self):
        print(f"Popular name: {self.name}")
        print(f"Family: {self.family}")
        print(f"Specie: {self.specie}")

class Felino(Animal):
    def sound(self):
        print("Meow")
class Canideo(Animal):
    def sound(self):
        print("Rowf")

Felix = Felino("Cat", "Felidae", "Felis catus")
Felix.show_info()
Felix.sound()

Bidu = Canideo("Dog", "Canideo", "Canis" )
Bidu.show_info()
Bidu.sound()