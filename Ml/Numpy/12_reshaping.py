import numpy as np
a = np.arange(10)
b = np.arange(12).reshape(3,4)
c = np.arange(8).reshape(2,2,2)

print(b)
#reshape:
b = np.arange(12).reshape(4, 3)
print(b)

#Transpose:
print(b)
print(np.transpose(b))
print(b.T)

#ravel:nd array into 1d 
print(b.ravel())
print(c.ravel())