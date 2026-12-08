try:
    a = int(input("Enter a number: "))
    print(a)
except ValueError:
    print("Enter a valid number")
else:
    print("I am inside else")
finally:
    print("Thanks you")