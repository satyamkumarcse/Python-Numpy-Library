'''joinning numpy arrays using stack method'''
'''
stack()
hstack()
vstack()
dstack()
column_stack()
'''

#stack() method,  joining is done along a new axis
#if axis is not mentioned axis=0 is assumed


# import numpy as np
# n1 = np.array([12,24,36,48,60])
# n2 = np.array([13,26,39,52,65])

# resarr = np.stack((n1,n2))
# print(resarr) 
#output:  
# [[12 24 36 48 60]
#  [13 26 39 52 65]]
# 
# #(2x5 array  is made)
# ressarr2 = np.stack((n1,n2),axis=1)
# print(ressarr2)

# [[12 13]
#  [24 26]
#  [36 39]
#  [48 52]
#  [60 65]] (5x2 array is made)

'''think of it like 
axis=0, stacking along row 
axis=1, stacking along colume'''


'''hstack()
stacking is done i a single row (h for horizontal)'''
import numpy as np
n1 = np.array([12,24,36,48,60])
n2 = np.array([13,26,39,52,65])

narry = np.hstack((n1,n2))
print(narry)
'''output: [12 24 36 48 60 13 26 39 52 65]
thus we can clearly see, stacking is done along row'''



'''vstack()
stacking along colume (v for vertical)'''

# import numpy as np
# n1 = np.array([12,24,36,48,60])
# n2 = np.array([13,26,39,52,65])

# narry = np.vstack((n1,n2))
# print(narry)
'''output
[[12 24 36 48 60]
 [13 26 39 52 65]]'''



#in 1d arrays, stack axis=0 and vstack has same output


'''dstack()

stacking along depth ie- height, using dstack method'''


# import numpy as np
# n1 = np.array([12,24,36,48,60])
# n2 = np.array([13,26,39,52,65])

# narry = np.dstack((n1,n2))
# print(narry)

'''stacking along depth dstack(())

[[[12 13]
  [24 26]
  [36 39]
  [48 52]
  [60 65]]]'''
'''output in a new third dimension always'''
'''d stack has output in third dimesnion always'''


'''stacking with axis=1, stack(())
[[12 13]
 [24 26]
 [36 39]
 [48 52]
 [60 65]]'''
'''stacking along 2d (no new dimension added)'''


# import numpy as np
# n1 = np.array([12,24,36,48,60])
# n2 = np.array([13,26,39,52,65])

# narry = np.column_stack((n1,n2))
# print(narry)
'''both the arrays are stacked along colume 
[[12 13]
 [24 26]
 [36 39]
 [48 52]
 [60 65]]'''



