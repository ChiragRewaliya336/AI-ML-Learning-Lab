import numpy as np
a=np.arange(1,11)
print(a)

#reshape
b=a.reshape(5,2) #(row,column)
print(b)

#np.ones: can create an array with element 1s
c= np.ones((3,4))
print(c)

#np.zeros
d=np.zeros((3,4))
print(d)

#for random btw 0 and 1
e= np.random.random((3,4))
print(e)


#np.linearspace:
f=np.linspace(-10,10,10) #(lower range,upper range, total num)
print(f)

#np.identity:
g=np.identity(4)
print(g)