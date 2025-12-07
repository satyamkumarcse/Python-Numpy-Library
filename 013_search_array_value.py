'''in a numpy array, we can search for a specific value using numpy.where() method
this methods returns the index where specfic element is found

numpy.where(n==x) ; im trying to find an element with value x in my array named as n '''

import numpy as np
n = np.array([10,20,30,40,50,60,40])

res = np.where(n == 40)
print("element valued as 40 is present at index:",res)
#element valued as 40, is present at index 3 and 6, numpy.where(n==x) printed it 

