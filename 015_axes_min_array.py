'''the convention of row,colume,axis=0,1 is reversed here compared to the stack,slice topic'''


'''in numpy the dimensions are called as axis
the rows are considered along axis 0(verticle)
the coumns are considered along axis 1(horizontal)'''

'''specifying axes will calculate min/max values along that specfic axes only'''

'''let us see an example to undrestand the concept of axis and the the maximum value using max() and min() method'''

import numpy as np
n = np.array([[2,5,7,55,6],[15,25,35,9,45],[100,200,300,400,500]])
print(n) #3x5 matrix


print("minimum value in the array is:",n.min())
print("minimum value along vertical axis is:",n.min(axis=0)) #this prints minimum value element from all the columns 
print("minimum value along horizontal axis is:",n.min(axis=1)) #this prints minimum value element from all the rows

print("maximum value in the array is:",n.max())
print("maximum value along vertical axis is:",n.max(axis=0)) #this prints maximum value element from all the columns 
print("maximum value along horizontal axis is:",n.max(axis=1)) #this prints maximum value element from all the rows