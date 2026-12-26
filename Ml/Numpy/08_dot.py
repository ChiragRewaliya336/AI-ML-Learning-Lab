import numpy as np
a= np.arange(12).reshape(3,4)
b= np.arange(12,24).reshape(4,3)

#condtn the col of 1st matrix == row of 2nd matrix eg (3,4).(4,3)✓ (3,4).(3,4)✗
print(np.dot(a,b))


a = np.arange(12).reshape(3,4)
b = np.arange(12,28).reshape(4,4)

print(a.shape)  # (3,4)
print(b.shape)  # (4,4)

print(a@b)

#log and expo:
print(np.log(a))
print(np.exp(a))