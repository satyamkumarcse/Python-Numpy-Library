'''finding LCM and HCF in numpy'''
'''LCM is found is numpy.lcm() method and gcd is found using numpy.gcd()'''

'''LCM for 2 numbers a,b'''

import numpy as np
a = 2
b = 5
lcm = np.lcm(a,b)
print("lcm of 2 and 5 is",lcm)


'''HCF/GCD of two numbers'''
c = 16
d = 4
hcf = np.gcd(c,d)
print("GCD of 16 and 4 is:",hcf)

a = 6
b = 11
c = np.lcm(a,b)
print(c)
d = np.gcd(a,b)
print(d)