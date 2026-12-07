lineno=1
with open("Python/Chapter9/practiceset9/log.txt") as f:
    lines = f.readlines()
for line in lines:
    if("python" in line):
        print("yes in line no. :",lineno)
        break
    lineno +=1
else:
    print("Not present")