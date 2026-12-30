import numpy as np 
#same shape 
a = np.arange(6).reshape(2,3)
b = np.arange(6,12).reshape(2,3)
print(a)
print("---")
print(b)
print("---")
print(a+b)
print("========")


#diff shape:
a = np.arange(12).reshape(4,3)
b = np.arange(12,15).reshape(3)
print(a)
print("---")
print(b)
print("---")
print(a+b)
print("========")


a = np.arange(3).reshape(1,3)
b = np.arange(3,6).reshape(3,1)
print(a)
print("---")
print(b)
print("---")
print(a+b)
print("======")


a = np.array([1])
b = np.arange(4).reshape(2,2)
print(a)
print("---")
print(b)
print("---")
print(a+b)
print("======")



#throw na error 
a = np.arange(12).reshape(4,3)
b = np.arange(12,18).reshape(2,3)
print(a)
print("---")
print(b)
print("---")
print(a+b)



