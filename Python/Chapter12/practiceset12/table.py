n= int(input("Enter a number: "))
table = [n*i for i in range(1,11)]
with open("Python/Chapter12/practiceset12/tables.txt","a") as f:
    f.write(f"Table of {n} is = {str(table)} \n")