#mean

'''we can perform statistical operations like mean,median, and standard deviation on numpy arrays'''


'''mean : average of all the readings/observations
numpy.mean() method is used to perfrom statistical operation on a numpy array'''

# import numpy as np
# n1 = np.array([15,20,25,30])
# n2 = np.array([65,75,85,95])

# print("array 1 is:",n1)
# print("array 2 is:",n2)
 
# n_mean1 = np.mean(n1)
# n_mean2 = np.mean(n2)

# print("array 1 mean: ",n_mean1)
# print("array 2 mean: ",n_mean2)



#median 


'''when a dataset is arranged in ascending or dscending order, median is defined as the central tendency or middle value of the given values
using median() method we will find'''


# import numpy as np
# n1 = np.array([15,20,25,30])
# n2 = np.array([65,75,85,95])

# print("array 1 is:",n1)
# print("array 2 is:",n2) 

# n_med1 = np.median(n1)
# n_med2 = np.median(n2)

# print(n_med1)
# print(n_med2)
 

 #standard deviation 
'''from a given dataset, standard deviation is defined as the deviation/amount of variation 
std() method is used'''


import numpy as np
n1 = np.array([15,20,25,30])
n2 = np.array([65,75,85,95])

print("array 1 is:",n1)
print("array 2 is:",n2) 

n_std1 = np.std(n1)
n_std2 = np.std(n2)

n_roundstd1 = round(n_std1,4)
n_roundstd2 = round(n_std2,4)

print("standard deviation for elements present in first array is:",n_roundstd1)
print("standard deviation for elements present in second array is:",n_roundstd2)











