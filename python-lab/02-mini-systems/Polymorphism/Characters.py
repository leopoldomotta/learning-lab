# Polymorphism
class Class():
    def attack(self):
        print("The character uses his hands to punch with ineffectively")

class Warrior(Class):
    def attack(self):
        print("The warrior uses his sword to attack.")

class Mage(Class):
    def attack(self):
        print("The mage uses his stick to spell.")

class Archer(Class):
    def attack(self):
        print("The archer uses his bow to shot arrows.")

# Objects
characteres = [Warrior(), Mage(), Archer()]

for c in characteres:
    c.attack()