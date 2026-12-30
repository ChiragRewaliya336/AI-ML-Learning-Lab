import numpy as np
a = np.random.random((3,3))
a = np.round(a*100)
print(a)

#mean/median/std/var:
print(np.mean(a))
print(np.mean(a,axis=1)) #row
print(np.mean(a,axis=0)) #column

#median
print(np.median(a))
print(np.median(a,axis=1)) #row
print(np.median(a,axis=0)) #column

#std:
print(np.std(a))
print(np.std(a,axis=1)) #row
print(np.std(a,axis=0)) #column

#var
print(np.var(a))
print(np.var(a,axis=1)) #row
print(np.var(a,axis=0)) #column