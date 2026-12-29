class Employer:
    def __init__(self, name, age, role, active):
        self.name = name
        self.age = age
        self.role = role
        self.active = active

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"role: {self.role}")
        if self.active:
            print(f"Active: Yes")
        else:
            print(f"Active: No")

    def hire(self):
        if active:
            active = False
        else:
            print("This employer is not active in this company")

    def promote(self, new_role):
        print(f"{self.name} is promoted to {new_role}")

Employer01 = Employer("Carl", 19, "Manager", True)
Employer02 = Employer("John", 34, "Mechanic", True)
Employer02.show_info()
Employer02.promote("Mechanic Senior")