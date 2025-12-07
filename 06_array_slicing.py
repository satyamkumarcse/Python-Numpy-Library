'''similarly like list slicing in python, array slicing works 
arr[start:end]
the end number is excluded '''

# import numpy as np
# m = np.array([12,34,56,32,45,89,67,90])
# print(m[1:3])
# print(m[2:5])
# print(m[5:])  #slicing from index 5 to last
# print(m[:4])

# '''now lets see, slicing 1D arrays with step'''
# l = np.array([0,5,10,15,20,25,30,35,40,45,50,55,60])
# print(l[2:10:2])
# print(l[1:10:2])   

'''slicing for a 2D arrays'''
import numpy as np
# m = np.array([[1,2,3,4,5,6,7,8,9],[11,12,13,14,15]]) this throws an error 
m = np.array([[1,2,3,4,5,6,7,8,9],[11,12,13,14,15,16,17,18,19]]) #the number of elemnents has to be same in the 1D arrays which are present within the 2D arrays, ie- all rows should have same number of elements, as arrays have a fixed rectagular shape
print("dimensions=",m.ndim)
print(m[1,2:6])
print(m[0,2:6])

'''slicing for both dimensions in numpy'''

import numpy as np
# q = np.array[[[1,2,3,4,5,6],[11,12,13,14,15,16]]]
# print(q[0:2,2:5])

'''output: 
[[3 4 5]
[13 14 15]]'''
 #(row_slice,colume_slice)


