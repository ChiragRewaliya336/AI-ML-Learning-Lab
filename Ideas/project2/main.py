#Guessing number
from random import randint
n = randint(1,100)
a = -1
gusses =0
while a!=n:
    gusses +=1
    a = int(input("Enter a number btw[1,100]: "))
    if a==n:
        print(f"You guessed the number in {gusses} attempts.")
        break
    elif a>n:
        print("Lower number please buddy.")
    else:
        print("Higher number please buddy.")
