'''dimension of an array in numpy is also called as rank of an array
we have 0D,1D and 2D OR multidimentional NUMPY ARRAYS'''

"""_.ndim prints dimention of the array"""

import numpy as np
n = np.array(25)
print(n)
print(n.ndim) 

'''here we have created a 0 dimentional array by passing just a single element (an array with an single element)'''

m = np.array([3])
p = np.array([3,6,9,12])
print(m,m.ndim)
print(p,p.ndim)


'''if we pass elements in a list, its an 1 dimentional array '''
q = np.array([[1,2,3],[3,4,5]])
print(q)
print(q.ndim)

'''we will get an 2 row - 3 colume array,its a 2 dimentional array'''
