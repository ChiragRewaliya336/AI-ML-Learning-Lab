import numpy as np
a = np.arange(10)
b = np.arange(12).reshape(3,4)
c = np.arange(8).reshape(2,2,2)
print("1d")
for i in a:
    print(i,end=" ")

print("\n2d=")
for i in b:
    print(i)

print("\n3d=")
for i in c:
    print(i)
print()

for i in np.nditer(c):
    print(i,end=" ")