'''intersection of 2 arrays using 1D method'''

'''intersection means finding common element between 2 arrays'''

'''if we want to get intersection of two arrays, use intersect1d(n1,n2) method'''

'''n1,n2 are the name of the arrays that we want to intersect'''


import numpy as np
# n1 = np.array([5,10,15,20])
# n2 = np.array([5,15,30,40])

# n_intsec = np.intersect1d(n1,n2)
# print('inntersected array is: ',n_intsec)


'''the intersect1d() method finds the intersection and also sorts the array, let us see an example'''

# n1 = np.array([10,50,30,100,60,40,1,2,3])
# n2 = np.array([80,50,90,100,40,70,2,3,4])

# n_intsec = np.intersect1d(n1,n2)
# print(n_intsec)

'''output is : [ 2  3 40 50 100] 

even when both the arrays were unsorted, the result is sorted '''



'''intersection and union (sets operations) between two arrays with different element'''

n1 = np.array([10,20,30,40,50])
n2 = np.array([60,70,80,90,100])

print(n1,"\n",n2)

n_intsec = np.intersect1d(n1,n2)
print(n_intsec)
n_intsec = np.union1d(n1,n2)
print(n_intsec)

'''

the output will be an empty  array (for intersection)
             : []    


'''


'''while subtracting two arrays, the common elements present in the array 1 will be subtracted and the rest of the elements of array 1 will be 
displayed'''
'''numpy.setdiff1d(array1,array2)'''


import numpy as np
n1 = np.array([5,10,15,20,25,30,35,40,45,50])
n2 = np.array([30,35,50,55,60,65,75,85,95,100])

print("first array is :",n1)
print("second array is :",n2)

n_diff = np.setdiff1d(n1,n2)
print("the array after taking diff is (n1-n2) :",n_diff)

'''let us see the result after swapping the parametres'''

n_diff = np.setdiff1d(n2,n1)
print("the array after taking diff is (n2-n1) :",n_diff)



