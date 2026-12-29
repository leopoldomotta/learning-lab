class College():
    def __init__(self, name, age, status):
        self.name = name
        self.age = age
        self.status = status
    def show(self):
        print(f"Name: {self.name}\nAge: {self.age}")
        print("Ativo" if self.status else "Inativo")

class Student(College):
    def __init__(self, name, age, status, curse):
        super().__init__(name, age, status)
        self.grade = curse
    def show(self):
        super().show()
        print("This is a studant.")

class Professor(College):
    def __init__(self, name, age, status, subject):
        super().__init__(name, age, status)
        self.subject = subject

class Assistent(College):
    def __init__(self, name, age, status, building):
        super().__init__(name, age, status)
        self.building = building

s1 = Student(name="John", age=21, status=True,curse="Administration")
s1.show()