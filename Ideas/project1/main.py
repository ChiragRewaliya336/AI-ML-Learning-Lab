import random
computer = random.choice([-1, 0, 1])
try:
    youstr = input("Enter your choice (s/w/g): ").lower()
    youdict = {
        "s": 1,
        "w": -1,
        "g": 0
    }
    you = youdict[youstr]

except KeyError:
    print("Invalid choice! Please enter s, w or g.")

else:
    print("You chose:", you)
    print("Computer chose:", computer)
    if computer == you:
        print("Draw")
    elif computer == -1 and you == 1:
        print("You win!")
    elif computer == -1 and you == 0:
        print("You lose!")
    elif computer == 1 and you == -1:
        print("You lose!")
    elif computer == 1 and you == 0:
        print("You win!")
    elif computer == 0 and you == -1:
        print("You win!")
    elif computer == 0 and you == 1:
        print("You lose!")
