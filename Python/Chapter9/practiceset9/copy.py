with open("Python/Chapter9/practiceset9/this.txt") as f:
   c = f.read()
with open("Python/Chapter9/practiceset9/this_copy.txt","w") as f:
   f.write(c)