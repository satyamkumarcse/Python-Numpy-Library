'''to initialize array, we can use numpy.zeros() method'''
# import numpy as np
# n = np.zeros([3,2])   #n = np.zeros([x,y]) (x rows and y colume)
# print(n)
# print(type(n))
# print(n.ndim)

'''since it has both, row axis and colume axis, its an 2d array'''

import numpy as np
m = np.zeros([4,4])
print(m)
print(type(m))
print(m.ndim)
'''
np.zeros() = for initilize 
np.array() = to create array 
np.astype() = to go from one datatype to another 
m.ndim = prints dimension of the array
'''

import numpy as np
q = np.zeros([2,3])
print(q,type(q))
print(q.ndim)


import numpy as np
n = np.zeros([4,5])
print(n)