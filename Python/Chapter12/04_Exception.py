try:
    a = int(input("Enter a number: "))
    print(a)
except ValueError:
    print("Enter a valid number")
finally:
    print("Thanks you")