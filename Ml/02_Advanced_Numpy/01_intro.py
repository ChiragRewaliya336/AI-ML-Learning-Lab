import time
import numpy as np
import sys

a = [i for i in range(1000000)]
b = [i for i in range(1000000, 2000000)]
start = time.time()
c = []
for i in range(len(a)):
    c.append(a[i] + b[i])
print("Python List:", time.time() - start)

d = np.arange(1000000)
e = np.arange(1000000, 2000000)
start = time.time()
f = d + e
print("NumPy Array:", time.time() - start)

#in terms of memory:
a = [i for i in range(1000000)]
print(sys.getsizeof(a))
d = np.arange(1000000,dtype=np.int16)
print(sys.getsizeof(d))