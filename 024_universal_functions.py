'''universal functions- ufuncs'''
'''numpy comes with many buildin math functions'''

#np.sqrt() (square root)
import numpy as np
n1 = np.array([1,4,9,16,25])
n_sq = np.sqrt(n1)
print(n_sq)


#exponential --> np.exp() -> e^x --> x is any integer (x is array element)

n1 = np.array([0.5,1,2,3,4])
n_e = np.exp(n1)
print(n_e)



#sin function , np.sin()
#all T functions are available

n1 = np.array([0,np.pi/2,np.pi,np.pi/4])
n_sin = np.sin(n1)
print(n_sin)

n_sin = np.cos(n1)
print(n_sin)
