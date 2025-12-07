'iteration means displaying each and every element of an array, using for in loops or other methods'

'iterate 1D array'
# import numpy as np

# m = np.array([1,2,3,4,5,6,7,8])
# for a in m:
#     print(a)
'''output:
1
2
3
4
5
6
7
8
'''


# print("type: ",type(m))
# print("data type: ",m.dtype)
# print("dimention: ",m.ndim)

'''iterate a 2D array'''
import numpy as np
'''3x2 matrix'''
n = np.array([[12,24],[36,48],[60,72]])
for a in n:
    print(a)
    '''output:
    [12 24]
    [36 48]
    [60 72]
    each row is iterated one by one'''
# print(n)
print(type(n))
print(n.dtype)
print(n.ndim)

'''iterating a 3D array'''
'''the 2D matrices in 3D array will get iterted one by one'''

m = np.array([[[1,2,3],[4,5,6],[7,8,9]],[[10,11,12],[13,14,15],[16,17,18]]])
for a in m:
    print('each 2D matrix / iteration',a)

print(type(m))
print(m.dtype)
print(m.ndim)
'''output:
 [[1 2 3]
 [4 5 6]
 [7 8 9]]  (each layer is iterated one by one)
[[10 11 12]
 [13 14 15]
 [16 17 18]]'''

'''int32 
int64 
32,64 = the no of bits used to store each integer'''

