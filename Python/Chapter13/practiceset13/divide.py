def divide(n):
    if n%5==0:
        return True
    return False
a =[1,233,23563,42345]
f= list(filter(divide,a))
print(f)