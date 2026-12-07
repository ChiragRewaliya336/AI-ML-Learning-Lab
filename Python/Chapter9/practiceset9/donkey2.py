words =["Donkey","bad","bhai","rahul"]
with open("Python/Chapter9/practiceset9/donkeys2.txt") as f:
       c = f.read()
for word in words:
       c = c.replace(word,"#####")
with open("Python/Chapter9/practiceset9/donkeys2.txt","w") as f:
       f.write(c)