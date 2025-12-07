'''to work with random numbers, numpy has a module called random'''
'''NumPy is a library of python &
import is a module of NumPy'''



'''generate a random number in numpy'''

# from numpy import random  
# n1 = random.randint(0,5)
# # random numbers will be generated from 0 to 5 
# n2 = random.randint(0,10)
# random numbers will be generated from 0 to 10
# print("random number generated b/w 0 and 5 is: ",n2)



'''generating a random number for an array'''
'''we will generate random numbers for an array, and size of the array with be set using 'size' parameter'''

# from numpy import random 
# n = random.randint(10,size=(3))
# '''this will generate an array with 3 elements, from 0 to 10 any number'''
# print(n)

# from numpy import random 
# n1 = random.randint(0,10,size=5)
# print(n1)

'''from an array having elements with some values, by using choice() method i can choose a random element(haveing a value)'''

# from numpy import random 

# n = random.choice([10,20,30,40,50,60,70,80,90,100])
# print('random no:',n)

import numpy as np
from numpy import random 
n = np.array([1,2,3,4])
n_r = random.choice(n)
print("yo",n_r)
