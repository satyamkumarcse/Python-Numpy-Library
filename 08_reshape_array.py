'number of elements in each dimension of an array is called as shape'
'we can use numpy.reshape() method to reshape the number of dimension, ie- reshape allow us to edit the number of elements in a dimension'
'by reshape() we can also add or remove dimension'

#1D array to 2D array:

# import numpy as np
# n = np.array([1,2,3,4,5,6]) 
# print("one dimentional array: ",n)
# resharry = n.reshape(2,3)
# print("two dimentional array:\n",resharry)

# #2D array to 1D array:
# m = np.array([[6,7,8],[10,11,12]])
# print(m)
# resharry = m.reshape(6,)
# print(resharry)




# #3d array to 1d array (flattening the array)
#flattening is also for making 1d array, it returns copy of an array

# p = np.array([[[12,24,36],[48,60,72]],[[56,78,90],[25,57,89]]])

# print(p)

# q = p.reshape(-1)
# # q = p.reshape(12,) #same output

# print(q)



#ravel -> it converts directly a particular array to 1D array
import numpy as np
nk = np.array([[1,2],[3,4],[5,6]])
print(nk)
n2 = nk.ravel()
print(n2)









# import numpy as np
# n2=np.array([[1,2,3],[4,5,6]])
# print(n2)
# n1 = n2.reshape(6,)
# print(n1)