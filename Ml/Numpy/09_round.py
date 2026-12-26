import numpy as np 
#round: round off to nearest int and floor round of to last int eg 6.9->6 and round 6.9->7 and ceil round off to next int eg 6.1->7
a = np.round(np.random.random((2,3))*100)
print(a)
a = np.floor(np.random.random((2,3))*100)
print(a)
a = np.ceil(np.random.random((2,3))*100)
print(a)

print(np.ceil(6.1))
print(np.round(6.6))
print(np.floor(6.9))