import numpy as np
a= np.arange(10)

#sigmoid:
def sigmoid(array):
    return 1/(1+1/np.exp(array))
print(sigmoid(a))

#mean square error:
actual = np.random.randint(1,50,25)
predicted = np.random.randint(1,50,25)
def ms(actual,predicted):
    return np.mean((actual-predicted)**2)

print(actual)
print(predicted)
print(ms(actual,predicted))

#binary cross entropy:
def binary_cross_entropy(y, p):
    return -np.mean(y * np.log(p) + (1-y) * np.log(1-p))