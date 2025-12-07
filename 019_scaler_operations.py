'''scaler operations on numpy arrays include performing addition,subtraction or multiplication and division on each element of a numpy array.'''



'''1) addition operation is adding (+) a value to each element of a numpy array.'''

# import numpy as np
# n1 = np.array([10,20,30,40,50])
# n2 = np.array([12,22,32,42,52])

# n1 = n1 + 10     #(scaler operation)
# n2 = n2 + 20      #(scaler operation)
# print("updated array n1: ",n1)
# print("updated array n2: ",n2)


'''subtration operation is, subtracting(-) a particular value from each and every element of an array'''



'''multiply'''

import numpy as np
# n1 = np.array([12,22,32,42,52])
# n2 = np.array([15,30,45,60,67])

# n1 = n1 - 12
# n2 = n2 - 16
# print(n1)
# print(n2)

# n1 = np.array([10,20,30,40,50])
# n2 = np.array([15,30,45,60,75])
# n1 = n1*3
# n2 = n2*5

# print(n1)
# print(n2)

'''divide'''



n1 = np.array([10,20,30,40,50])
n2 = np.array([15,30,45,60,75])
n1 = n1/3
n2 = n2/5
n11 = np.round(n1,3)
n22 = np.round(n2,3)

print(n11) #thus it has been rounded to 3 decimal places
print(n22)

# numpy.round(array_name,the digit till where you want to round) is used to round the decimal values


'''in both cases, division and multiplication operation is performed on each and every element of numpy array'''






