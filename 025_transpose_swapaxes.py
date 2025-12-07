#we can use np.transpose() to transpose a given array (matrix inside it)

import numpy as np

# n1 = np.array([[1,2],[4,5]])
n1 = np.array([[[1,2,3]],[[4,5,6]],[[7,8,9]]])
print(n1.shape)


print(n1)
n1_t = np.transpose(n1)
print(n1_t)



#swapaxes -> it swaps two specific axes in a matrix

