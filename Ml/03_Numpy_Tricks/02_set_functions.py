import numpy as np
a = np.array([1,2,3,4,5,6])
b = np.array([1,4,6,7,8,85,5])

#union:
print(np.union1d(a,b))


#intersection:
print(np.intersect1d(a,b))


#setdiff:(a,b)->a-b or vice versa
print(np.setdiff1d(a,b))


#setxor: remove common
print(np.setxor1d(a,b))


#in1d: like membership
print(np.isin(a,1))
print(a[np.isin(a,1)])


