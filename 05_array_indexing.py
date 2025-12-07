'''through array indexing we can easily access array elements'''

'''if im creating 0D,1D,2D OR Multidimentional array ,i can easily peform indexing'''

'''similar to python, element 1 is at index 

negative indexing is also defined'''

#1D array 
# import numpy as np
# n = np.array([13,56,34,78,67])
# print(n)
# print(n[0])
# print(n[-5])

# print(n[3]) 
# print(n[-2])  #3 = -2 
# #2D array
# '''accessinng elements work as a matrix in a 2D array
# d[y,z]  y row(index) and z colume(index) '''
# '''here we accessed 1d elements from a 2d array
# if first element = index zero, in similar manner first row = index zero'''

# '''during indexing think of arrays as matrices (row,colume)'''
# n = np.array([[1,3,5],[4,8,12]])
# print(n)
# print(n[0,0])
# print(n[0,1])
# print(n[0,2])
# print(n[0,-3])
# print(n[0,-2])
# print(n[0,-1])
# '''now 2nd row elements from a 2d array'''
# print(n[1,0])
# print(n[1,1])
# print(n[1,2])
# print(n[1,-3])
# print(n[1,-2])
# print(n[1,-1])
# m = np.array([[1,3,5],[4,8,12],[3,4,9]])
# print(m)
# print("dimension=",m.ndim) #dimension is 2
# print(m[2,0])
# print(m[2,1])
# print(m[2,2])
# print(m[2,-3])
# print(m[2,-2])
# print(m[2,-1])
# p = np.array([[1,3,5]]) #dimension is 2

# print(p.ndim)
import numpy as np
w = np.array([[[12,23,43]]]) 
d = np.array([[[67,89,79]],[[20,78,56]],[[93,56,34]],[[95,70,45]]]) # here this 3d array has  2, 2d array
# think that 3d array consists of combination of 2d array 
# print(w.ndim)
print(d)
#  #[x,y,z]   x= LAYER INDEX , Y = ROW INDEX OF A 2D ARRAY , Z = COLUME INDEX OF A 2D ARRAY { INDEX = COUNT -1 }
#IN EACH AND EVERY LAYER, THERE IS ONLY 1 ROW IE- ROW INDEX = 0



print(d[0,0,0])
print(d[0,0,1])
print(d[0,0,2])

print(d[1,0,0])
print(d[1,0,1])
print(d[1,0,2])

print(d[2,0,0])
print(d[2,0,1])
print(d[2,0,2])

print(d[3,0,0])
print(d[3,0,1])
print(d[3,0,2])

print(d[-1,0,-3])
print(d[-1,0,-2])
print(d[-1,0,-1])

'''
np.array() = 0D
np.array([]) = 1D
np.array([[]]) = 2D
np.array([[],[],[]]) = 2D (COMINATION OF 1D) (imagine matrix) (row index,colume index)
np.array([[[]]]) = 3D
np.array([[[]],[[]],[[]]]) =3D (COMBINATION OF 2D) (layer index,row index,colume index)
'''








def maximum(*args):
    l = []
    for arg in args:
        arg.append(l)
    print(max(l))
        

maximum(1,2,3,4,5,6,7,8,9,10)
# maximum(23,42,33,4,3,3,4,443,243,233,2,2333,444,3,33,333,223444)



