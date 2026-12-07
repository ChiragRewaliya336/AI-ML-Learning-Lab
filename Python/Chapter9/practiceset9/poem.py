with open("Python/Chapter9/practiceset9/poems.txt") as f:
    c = f.read()
    if ("twinkle" in c):
        print("Yes")
    else:
        print("No")