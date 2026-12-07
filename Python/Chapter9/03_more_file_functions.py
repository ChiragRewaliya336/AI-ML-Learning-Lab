with open("Python/Chapter9/file.txt") as f:
    lines = f.readlines()
    print(lines,type(lines))
    f.close()