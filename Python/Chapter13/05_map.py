from  functools import reduce
l =[1,2,3,4,5]
square = list(map(lambda x:x*x,l))
print(square)


def even(n):
    if n%2==0:
        return True
    return False
onlyeven =filter(even, l)
print(list(onlyeven))

def sum(a,b):
    return a+b

mul = lambda x,y:x*y
print(reduce(sum,l))
print(reduce(mul,l))