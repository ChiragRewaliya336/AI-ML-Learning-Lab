with open("Python/Chapter9/practiceset9/this.txt") as f:
    c1 = f.read()
with open("Python/Chapter9/practiceset9/this_copy.txt") as f:
    c2 = f.read()
if c1==c2 :
    print("Same")
else:
    print("Not")