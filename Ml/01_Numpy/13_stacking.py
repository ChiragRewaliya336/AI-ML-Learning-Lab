import numpy as np
a = np.arange(12).reshape(3,4)
b = np.arange(12,24).reshape(3,4)
#!same shape required
#horizontal satcking
print(np.hstack((a,b,a,b)))


#vertical satcking
print(np.vstack((a,b,a,b)))