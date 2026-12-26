import numpy as np
a= np.arange(10,dtype=np.int32) #1d mateix
b = np.arange(12,dtype=float).reshape(3,4) #2d matrix
c = np.arange(8,dtype=np.int64).reshape(2,2,2) #3d matrix

#ndim:
print(a.ndim)
print(b.ndim)
print(c.ndim)

#shape:
print(a.shape)
print(b.shape)
print(c.shape)

#size:no of items:
print(a.size)
print(b.size)
print(c.size)
print()

#item size: tell the size of every item occupied by it in the memory:
print(a.itemsize)
print(b.itemsize)
print(c.itemsize)

#dtype:show the data type:
print(a.dtype)
print(b.dtype)
print(c.dtype)

#changing data type:
t=c.astype(np.int32)
print(t.dtype)