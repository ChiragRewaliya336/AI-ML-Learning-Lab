class Employee:
    lang = "py"
    salary = 1200000
    def getinfo(self):
        print(f"The language is {self.lang}.The salary is {self.salary}")
    @staticmethod
    def greet():
        print("Good morning")
chirag = Employee()
chirag.getinfo()
chirag.greet()