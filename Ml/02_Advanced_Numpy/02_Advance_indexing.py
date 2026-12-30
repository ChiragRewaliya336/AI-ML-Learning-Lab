import numpy as np 
a = np.arange(24).reshape(6,4)
# print(a)
# print(a[1,2])
# print(a[::2])

#Fancy Indexing
# print(a[[0,2,3]])
# print(a[[0,2,3,5]])
# print(a[:,[0,2,3]])

#boolean indexing:
b = np.random.randint(1,100,24).reshape(6,4)
print(b)
#number that greater than 50 present in matrix:
print(b[b>50])
#even number
print(b[b%2==0])

#number greator than 50 and even 
print(b[(b>50) & (b%2==0)])

#number not divisible by zero
print(b[b%7!=0])