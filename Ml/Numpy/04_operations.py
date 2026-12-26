import numpy as np
a= np.arange(12).reshape(3,4)
b= np.arange(12,24).reshape(3,4)

#Scalar operations:
    #arithmetic operation:
print(a)
print("Add",a+2)
print("Sub",a-2)
print("Mul",a*2)
print("Pow",a**2)
print("Div",a/2)
print("Rem",a%2)

    #relational operation:
print(b)
print(b>20)
print(b<20)
print(b==20)
print(b>=20)
print(b<=20)


#vector operation:
    #arithmetric operation:
print(a)
print(b)
print(a+b)
print(a-b)
print(a*b)
print(a/b)