def great():
    a = int (input("Enter a number: "))
    b = int (input("Enter a number: "))
    c = int (input("Enter a number: "))
    if a>c and a>b:
        return a
    elif b>a and b>c:
        return b
    else:
        return c

great()