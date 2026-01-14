import numpy as np 

a=np.array([3,5,6])
print(a)
print(a.ndim)
print(a.shape)
b=np.array([[1,2,3,4],[5,6,7,4]]) # numpy arrays require all rows to have the same number of columns so 4x3 is not possible
print(b)
print(b.ndim)
print(b.shape)