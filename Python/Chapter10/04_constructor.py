class Employee:
    lang ="Python"
    salary =12000000
    def __init__(self,name,salary,lang): #dunder method which is automatically created
        self.name = name
        self.lang = lang
        self.salary = salary
        print("I am creating object")
    def getinfo(self):
            print(f"The language is {self.lang}.The salary is {self.salary}")
    @staticmethod
    def greet():
        print("Good morning")


chirag = Employee("Chirag",1200000,"Java")
chirag.getinfo()
chirag.greet()