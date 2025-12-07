'''we can sum,subtract,multiply,divide numpy arrays using sum(),subtract(),multiply(),divide() methods
'''



# 1)
'''sum(), will add each and every element of both the arrays, and the result will be displayed in a new array.

in sum() method, the parametres are given inside a tuple or list --- sum(()) OR SUM([])
because this is an aggregation function and it collapse dimensions, they need an axis parameter to know which axis/axes to reduce'''

'''i) add the elements of a numpy array'''

import numpy as np
n1 = np.array([15,20,25,30])
n2 = np.array([65,75,85,95])

print("array1:",n1)
print("array2:",n2)

resarr = np.sum((n1,n2))
resarr = np.sum([n1,n2]) 
print('sum of both arrays is :',resarr)

'''output: 410 
(all the elements are simply added from both)'''




'''ii) add only colume values of numpy array using axis parameter (opposite convention is followed)''' 

# import numpy as np
# n1 = np.array([15,20,25,30])
# n2 = np.array([65,75,85,95])

# print("array1:",n1)
# print("array2:",n2)

# resarr = np.sum([n1,n2],axis=0)
# print("result after adding only colume values we get:",resarr)

# output:  [ 80  95 110 125]

'''iii) now we will sum only individual array values, ie- summing the row values using axis parameter'''


# import numpy as np
# n1 = np.array([15,20,25,30])
# n2 = np.array([65,75,85,95])

# print("array1:",n1)
# print("array2:",n2)

# resarr = np.sum([n1,n2],axis=1)
# print("the sum after adding only row values (summing individual arrays:)",resarr)
"""output: [ 90 320] here 90= sum of all the elements of array n1, 320= of array n2"""





'''list of aggeregation fxns (that need parameter in tuple or list and reduce dimensions)

np.sum()
np.prod()
np.mean()
np.median()
np.std()
np.var()
np.min()
np.max()
np.argmin()
np.argmax()'''

























#2)
'''subtracting arrays and taking diff(set operations) is different'''

# import numpy as np

# n1 = np.array([15,20,25,30])
# n2 = np.array([65,75,85,95])

# print("first array is:",n1)
# print("second array is:",n2)

# n_sub = np.subtract(n1,n2)
# print("after subtractinng the arrays we get: ",n_sub)

'''OUTPUT:  [-50 -55 -60 -65] (subtraction done along colume)

axis = 0,1 concept (sum) not applied in subtract'''


# 3)
'''multiplying 2 numpy arrays'''

# import numpy as np
# n1 = np.array([15,20,25,30])
# n2 = np.array([65,75,85,95])

# print("array1:",n1)
# print("array2:",n2)

# n_mul = np.multiply(n1,n2)
# print("new array after multiplying:",n_mul)
'''multiplication is done along colume'''


# 4) divide numpy arrays
'''the divide() METHOD divides elements of one array with elements of another, it divides and displays the result in a new array'''



import numpy as np
n1 = np.array([15,20,25,30])
n2 = np.array([65,75,85,95])

print("array1:",n1)
print("array2:",n2)

n_div = np.divide(n1,n2)
print(f"new array after dividing:",n_div)
n_div = np.divide(n2,n1)
print(f"new array after dividing:",n_div)

#in subtract,multiply,divide() all are done colume