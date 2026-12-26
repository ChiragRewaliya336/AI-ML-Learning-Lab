import numpy as np
a = np.random.random((3,3))
a = np.round(a*100)
print(a)

#max
print(np.max(a))

#sum
print(np.sum(a))

#prod
print(np.prod(a))

#min of all row: 0->col 1->row
print(np.min(a,axis=1))
print(np.min(a,axis=0))
#Note: if you apply the sum and prod function for any row||column that it will sum or prod of elment or respectively


