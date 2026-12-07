word ="Donkey"
with open("Python/Chapter9/practiceset9/donkeys.txt") as f:
       c = f.read()
cn = c.replace(word,"#####")
with open("Python/Chapter9/practiceset9/donkeys.txt","w") as f:
       f.write(cn)