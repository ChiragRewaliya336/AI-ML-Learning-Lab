class Employee:
    company ="Tech"
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

class Programmer(Employee):
    company ="Infotech"
    def __init__(self, name, salary,language):
        super().__init__(name, salary)
        self.language = language
    def showlang(self):
        print(f"The Employee {self.name} and he is good in {self.language}")

e =Employee("Chirag",1200000)
b = Programmer("Chirag",12000,"Java")
e.show()
b.showlang()