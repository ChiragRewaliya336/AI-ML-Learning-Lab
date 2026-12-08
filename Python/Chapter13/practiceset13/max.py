from functools import reduce
a =[1,233,23563,42345,8756,6767667,437834]
def great(a,b):
    if a>b:
        return a
    return b
print(reduce(great,a))