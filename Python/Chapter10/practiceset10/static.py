class Math:
    def __init__(self,number):
        self.number = number
    def square(self):
        print(f"The square is {self.number*self.number}")
    def cube(self):
        print(f"The cube is {self.number*self.number*self.number}")
    @staticmethod
    def hello():
        print("Hello World.")

p = Math(4)
p.cube()
p.square()
p.hello()