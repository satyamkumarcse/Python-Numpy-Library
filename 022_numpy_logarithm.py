'''python numpy has some predefined functions to work with logs, such as numpy.log2(), numpy.log10() etc'''

#calculating log2 for base 10
'''the log 2 value will be calculated for each and every element of the input array'''

# import numpy as np

# n = np.array([1,2,3,4,5])
# print("array: ",n)
# n_log2 = np.log2(n)
# print("the log2 base 10 of all the elements in the array is: ",n_log2)

import numpy as np
n = np.array([1,2,3,4,5,10,100,1000])
print('array',n)
n_log10 = np.log10(n)
print("the log10 base 10 of all the elements in array :",n_log10)

'''each and every element of the array will be taken in arguement of the np.log2() oe np.log10()'''