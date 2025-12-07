'''similarly like python, in numpy we have several datatypes

b - boolean 
i - integer
u - unsigned integer 
f - float
c - complex float 
m - timedelta
M - datetime
O - object 
S - string 
U - unicode string'''

'''lets create arrays and get thier datatype and know conversion from one datatype to another'''

'''let us look at a numpy array with integers'''
import numpy as np

n = np.array([2,4,6]) #here we used array method to create an array
print(n.dtype) #we printed the data type using the dtype property
#output: int64 is the type for our array with integers 

'''get datatype of the elements present in a numpy array using dtype property'''

import numpy as np

# n = np.array(["hi","hello","satyam","shyam"])
# print(n.dtype)
'<U6 is the output where U = unicode string, 6=maximum characters input'




# '''now let us set datatype size of a numpy array'''
# n = np.array(["hi","hello","shubh","shyam","kumar"],dtype = "S5")
# print(n)
# print(n.dtype)
# '''output: S=string,5=maximum characters'''

# m = np.array(["hi","hello","satyam kumar singh","shyam gayke","kumar sanu mishra"],dtype = "S9")
# print(m)
# print(m.dtype)

# n = np.array(["hi","hello","shubh","shyam","kumar"],dtype = "U5")
# print(n)
# print(n.dtype)
# '''output: S=string,5=maximum characters'''

# m = np.array(["hi","hello","satyam kumar singh","shyam gayke","kumar sanu mishra"],dtype = "U9")
# print(m)
# print(m.dtype)


#if lenght of dtype is not mentioned, the string of max characters is assumed to be the lenght

'''in the above example, my name (satyam kumar singh) had more than 9 characers, so it was not printed, numpy truncate it to "satyam ku" ie- upto 9 characters'''
'''trucinate - shorten something by cutting off the end'''
'''unicode string (U)- can store special char(of any language or emojies), occupy 4 byte
   string (S) - occupy 1 byte(b), cant store emojies and foreign language words
   the string element when printed precedes by b"    "    '''





'''conversion from one data type to another using astype()

i) we will use astype() to create a copy of an array and then set the new data type, this is how you can convert one data type to another '''

# import numpy as np
# n = np.array(["10","12","14","8","9"]) #np.array method is used to create an array
# print(n)
# print(n.dtype)

# n2 = n.astype("i") #we used astype to copy the initial array and set another datatype (here i) to the copied array 
# print(n2)
# print(n2.dtype)



import numpy as np
n_str = np.array(["12","23","56","78","43"])
n_int = n_str.astype("i")
print(n_int)




















# import numpy as np
# n = np.array([12,24,36,48,45])
# print(n,n.dtype)
# n2 = n.astype("U2")
# n2 = n.astype("U1") #ITS GOOD IF WE SPECIFY THE LENGHT OF THE DATATYPE
# print(n2,n2.dtype)


