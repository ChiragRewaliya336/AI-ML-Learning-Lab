import numpy as np
import matplotlib.pyplot as plt
#straight:
# a = np.linspace(-10,10,50)
# b = a
# plt.plot(a,b)
# plt.show()

# #parabola
# a = np.linspace(-10,10,50)
# b = a**2
# plt.plot(a,b)
# plt.show()


#sin(x)
# a = np.linspace(-10,10,50)
# b = np.sin(a)
# plt.plot(a,b)
# plt.show()


#sin(x)
a = np.linspace(-10,10,50)
b = a*np.log(a)
plt.plot(a,b)
plt.show()