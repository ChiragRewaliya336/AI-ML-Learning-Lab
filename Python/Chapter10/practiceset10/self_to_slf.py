class Math:
    def __init__(slf,number):
        slf.number = number
    def square(self):
        print(f"The square is {self.number*self.number}")
    def cube(self):
        print(f"The cube is {self.number*self.number*self.number}")

p = Math(4)
p.cube()
p.square()