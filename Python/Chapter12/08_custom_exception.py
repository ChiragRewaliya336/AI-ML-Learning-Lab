
class VotingError(Exception):
    pass


try:
    age = int(input("Enter your age: "))

    if age < 0:
        raise VotingError("Age cannot be negative!")

    if age < 18:
        raise VotingError("You are not eligible to vote!")

    print("You are eligible to vote!")

except ValueError:
    print("Please enter a valid number!")

except VotingError as e:
    print("Error:", e)
