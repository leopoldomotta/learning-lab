class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def show_user(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

class Employer(User):
    def __init__(self, name, age, role):
        super().__init__(name, age)
        self.role = role

    def work(self):
        print(f"{self.name} works as {self.role}.")
  
class Costumer(User):
    def __init__(self, name, age, balance):
        super().__init__(name, age)
        self.balance = balance
    def buy(self, value):
        if value <= self.balance:
            print(f"Transation approved!")
        else:
            print(f"Insufficient balance")

UID001 = Employer("Leopoldo", 23, "manager")
UID002 = Costumer("Mariana", 21, 200)

UID001.show_user()
UID002.show_user()
UID002.buy(30)