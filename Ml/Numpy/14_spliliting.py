import numpy as np
a = np.arange(12).reshape(3,4)
b = np.arange(12,24).reshape(3,4)

c= np.hstack((a,b))
print(c)

#spliting is reverse of stacking
print(np.hsplit(c,2))

print(np.vsplit(c,3))