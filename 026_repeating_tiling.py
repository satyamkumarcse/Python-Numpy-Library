#repeat (each element of array is repeated n times)
# np.repeat()
# 
#  numpy.repeat(array_name,n)

import numpy as np
n1 = np.array([1,2,3])
print(np.sum(n1))
# n_r = np.repeat(n1,2)    output: [1 1 2 2 3 3] (each element of array is repeated twice )
n_r = np.repeat(n1,3)
print(n_r)


# tile  
# np.tile()
#tile -> repeats the whole array n times

n_tr = np.tile(n1,2)
n_tr = np.tile(n1,3)
print(n_tr)
