'''split means to break/slash an array into multiple arrays. to split an array, use the array_split() method.'''

'''array_split(array_name,split_num)
splitnum= count of number of splits'''


# splitting a 1D array
import numpy as np
n = np.array([1,2,3,4,5,6,7,8,9,10])
print(n)
print('iterating the array: ')
for a in n:
    print(a)

resaary = np.array_split(n,2)
print(resaary)

print("iterating the splitted array: ")
for b in resaary:
    print(b)

'''if we try to iterate the splitted array, the iteration will be done individually for both'''


#accessing an 1D array that was splitted into two parts individually
'''in order to access a splited 1D array, use the index number for the array you want to display'''
# try:

#     import numpy as np
#     m1 =  np.array([1,2,3,4,5,6,7,8,9])
#     print(m1)
#     ressare = np.array_split(m1,2)
#     print("initial array after splitting",ressare)
#     print("\n accessing 1st array of splitted original array:",ressare[0])  #index 0 is used to access the first broken part
#     print("accessing 2st array of splitted original array:",ressare[1])  #index 1 is used to access the second broken part
# except Exception as e:
#     print(e)




'''splitting 2D array and accessing it individually'''

import numpy as np
n = np.array([[12,24,36],[48,60,72]])
print(n)

resarray = np.array_split(n,2)
print(resarray)

print("accessing the broekn part of 2d array")
print(resarray[0])
print(resarray[1])
