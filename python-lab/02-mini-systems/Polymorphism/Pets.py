class Dog:
    def song(self):
        print("Wowf!")

class Cat:
    def song(self):
        print("Meow!")

pets = [Dog(), Cat()]

for p in pets:
    p.song()