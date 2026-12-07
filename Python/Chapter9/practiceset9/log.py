with open("Python/Chapter9/practiceset9/log.txt") as f:
    c = f.read()
    if("python" in c):
        print("yes")
    else:
        print("No")