class Programmer:
    company = "Microsoft"
    def __init__(self,name,salary,pincode):
        self.name = name
        self.salary = salary
        self.pincode = pincode

p = Programmer("Chirag",120000,131154303)
print(p.name,p.pincode,p.salary)
r = Programmer("Rohan",120000,131100003)
print(r.name,r.pincode,r.salary)