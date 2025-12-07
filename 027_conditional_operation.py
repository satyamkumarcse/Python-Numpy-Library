#let us first take 1D array and simple examples


#where 
#it is used to return indices or elements based on a condition 

import numpy as np
n = np.array([1,2,3])
result = np.where(n<2,"low","high")   #numpy.where(array_name<element_value,print(<),print(>+))
print(result)
#output: ['low' 'high' 'high']
result = np.where(n<=2,"low","high")
print(result)
#output: ['low' 'low' 'high']



#argwhere 
#argwhere is a function that returns the indices of array elements that satisfy a condiditon (1D)

n = np.array([10,15,25,35,45])
n_a = np.argwhere(n>24)
print(n_a)
'''output:
[[2]
 [3]
 [4]]
at index 2,3 and 4 the value of element is greater than 24 '''


#now for multiple conditions we can use np.logical_and , np.logical_or etc....

n_l = np.logical_and(n<36,n>34)
print(n_l)
#so for only index (3) = 35, condition is true, thus its printed


n_l = np.logical_and(n<36,n>9)
print(n_l)



#for 2D array ARGWHERE returns (row,colume) of indices where the condition is satisfied

n = np.array([[1,2,3],[4,5,6],[7,8,9]])
n_a = np.argwhere(n>5)
print(n_a)

#output 
'''
[[1 2]
 [2 0]
 [2 1]
 [2 2]]
 '''

# for 3D (layer,row(2d),colume(2d))


'''IN PYTHON WE HAVE AND AND OR(|,^), SIMILARLY IN NUMPY WE HAVE logical_and and logical_or'''

#logical and 

n = np.array([100,2,3,4,5,6])
n_l = np.logical_and(n>3,n<6)
print(n[n_l]) #this prints the elements
print(n_l) #this prints true and false

#logical or
n_l = np.logical_or(n<4,n>5)
print(n_l)
print(n[n_l])


n = np.array([23,56,78,90,123,456,789,1110])
nlo = np.logical_or(n>400,n<100)

print(nlo)
print(n[nlo])