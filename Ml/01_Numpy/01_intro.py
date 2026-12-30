import numpy as np
#1d array:vector
a=np.array([1,2,3,4])
print(a)
print(type(a))

#2d array:matrix
b= np.array([[1,2,3,4],[4,5,6,7]])
print(b)
print()

#3d array:3d tensor
c=np.array([
    [[1,2],
    [3,4]],
    [[5,6],
    [7,8]]
    ])
print(c)   

#Custom type of array:
d=np.array([1,2,3,4], dtype=float)
print(d)