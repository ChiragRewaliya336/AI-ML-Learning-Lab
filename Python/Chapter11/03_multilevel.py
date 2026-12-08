class Employee:
    name ="Chirag"
    salary =1200000
    def show(self):
        print(f"The name of Employee is {self.name} and the salary is {self.salary}")

class Code(Employee):
    language = "Python"
    def printLang(self):
        print(f"Out of all the languages here is your language: {self.language}")

class Programmer(Code):
    company = "Microsoft"
    def showlang(self):
        print(f"The company is {self.company} and he is good with {self.language} language")

p = Programmer()
p.show()
p.printLang()
p.showlang()