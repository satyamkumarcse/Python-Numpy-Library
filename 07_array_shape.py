'''array shape in numpy'''
'''
the number of elements in each dimension of an array is called shape
numpy.shape    is used to get shape of an array'''

'''for 0D array'''

# import numpy as np

# m = np.array(10)
# print(m)
# print(m.ndim)
# print(m.shape)
# () --> is known as shape of 0D array

'''for 1D array'''

import numpy as np
n = np.array([10,20,30,40])
print(n)
print(n.ndim)
print(n.shape)
# (4,) 4 is the no of element, and shape is represented like this

'''for 2D array'''

p = np.array([[1,3,5],[4,8,12]]) #here we have make a 2x3 matrix
print(p)
print("dimension=",p.ndim)
print(p.shape) # row x colume (row,colume)  :    is shown in shape 

r = np.array([[[1,2,3],[4,5,6]],[[2,3,4],[78,90,68]]])
print(r)
print("dimensions=",r.ndim)
print(r.shape)
'''output: (2, 2, 3)''' # shape is represented in (x,y,z) no of 2d array,total rows in a 2d array,total no of colume in a 2d array

import numpy as np
n = np.array([[[1],[2]],[[3],[4]],[[5],[6]]])
print(n)
print(n.ndim)
print(n.shape)
#output (total no of 2d array,total no of rows in a 2d array,total no of colume) = (3,2,1)


