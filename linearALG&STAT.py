import numpy as np
a=np.ones((2,3))
b=np.full((3,7),69)
print(np.matmul(a,b)) # matrix multiplication matmul is the function other wise it will show an error if we directly do it 
c=np.identity(4)
print(np.linalg.det(c)) # determinant of matrix
### There are many more functions in numpy.linalg like inverse, eigenvalues ,etc. refer documentetion for more details

############ Reorganizing Arrays  WITH NUMPY ##############
before=np.array([[1,2,3,4,5,6],[7,8,9,10,11,12]])
after=before.reshape((3,4)) # reshaping 2x6 array to 3x4 array
print(before)
print(after)
#### STACKING ARRAYS ######
v1=np.array([1,2,3]) 
v2=np.array([4,5,6])
print(np.vstack([v1,v2,v1,v2,v1,v1])) # vertical stacking
print(np.hstack([v1,v2,v1,v2,v2,v2,v1,v1,v1,v1])) # horizontal stacking


