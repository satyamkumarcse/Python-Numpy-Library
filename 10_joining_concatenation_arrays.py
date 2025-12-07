'''we can join two or more arrays in a single array using 
1) concatenate() method (joining along with axis(same axis))
2) stack methods (joins but not along same axis)'''
'''for joining two or more arrays, we used keys in sql, unlike numpy'''

'''joining using concatenate() method
concatenate takes arguement in tuple or list 
concatenate(())
or 
concatenate([])'''



import numpy as np
n1 = np.array([12,24,36,48,60])
n2 = np.array([13,26,39,52,65])

# new_array = np.concatenate([n1,n2])
new_array = np.concatenate((n1,n2))
print(new_array)

