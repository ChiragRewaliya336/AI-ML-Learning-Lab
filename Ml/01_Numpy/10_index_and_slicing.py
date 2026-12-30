import numpy as np
a = np.arange(10)
b = np.arange(12).reshape(3,4)
c = np.arange(8).reshape(2,2,2)

#indexing
print(a[-1])

# #2d:
print(b)
print(b[1][2])
print(b[-1])

#3d:
print(c)
print(c[1,0,1])
print(c[0,1,0])
print(c[0,0,0])
print(c[1,1,0])

#slicing:
#1d:
print(a)
print(a[2:5])
print(a[2::2])
print(a[::2])
print(a[-9:])

#2d:
print(b)
print(b[0,:])
print(b[:,2])
print(b[1:,1:3])
print(b[::2,::3])
print(b[::2,1::2])
print(b[1:2,::3])
print(b[:2,1:])

#3d:
c=np.arange(27).reshape(3,3,3)
# print(c)
print(c[::2,:,:])
print(c[0,1,:])
print(c[1,:,1])
print(c[2,1:,1:])
print(c[::2,0,::2])
print(c[0])