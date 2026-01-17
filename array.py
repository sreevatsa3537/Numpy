# IN numpy we can store data in any int type like  usually for list we use int but in numpy we can use int8,int16,int32,int64 
# depending on the size of data we are storing the smaller the size the lesser memory it will take but the range of values
# will also be less
# numpy arrays are contiguous blocks of memory which makes them faster than lists for numerical computations
# What contiguous memory actually means  Contiguous memory means the array’s data lives in one continuous block of RAM,
# laid out back-to-back.
# default data type in numpy is int64 for integers and float64 for floating-point numbers

import numpy as np 

a=np.array([3,5,6])
print(a)
print(a.ndim)# a is 1 dimensional array
print(a.shape) # understand it as a matrix with m rows and n columns so here it is 3x1 matrix it'll give (3,) as output
print(a.dtype) # default data type is int64 means 64 bits 
print(a.itemsize) # size of each element in bytes so here it is 8 bytes means 64 bits
print(a.nbytes) # total size of array in bytes so here it is 3*8=24 bytes
b=np.array([[1,2,3,4],[5,6,7,4]]) # numpy arrays require all rows to have the same number of columns so 4x3 is not possible
print(b)
print(b.ndim)
print(b.shape)
# ------- Accessing,changing elements in numpy array -----------
z=np.array([[1,2,3,4,5,6,7,8],[8,9,10,11,12,13,14,15],[16,17,18,19,20,21,22,23]])
# get a specific element use like [row,column]
print(z[1,4]) # 12 
print(z[0,:]) #prints first row
# getting a little more fancy [startindex:endindex:stepsize]
print(z[0,1:6:2]) # prints elements from index 1 to 5 with step size of 2 so output is [2 4 6]
z[2,5]=99 # changing element at 2nd row and 5th column to 99
print(z)
z[:,3]=50 # changing entire 3rd column to 50
print(z)
print(z.ndim)
# a 3-D array
y=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(y)
print(y.ndim)
print(y.shape)
# to access elements in 3-D array use [depth,row,column] outside to inside 
print(y[0,1,0]) # 4
# INitializing different types of arrays
typ1=np.zeros((3,3,3))
print(typ1) # 3-D array with all elements as 0
typ2=np.ones((2,4))
print(typ2) # 2-D array with all elements as 1
typ3=np.full((2,3,4),7)# shape and then outside value
print(typ3) # 2-D array with all elements as 7
typ4=np.full_like(typ2,5) # shape taken from typ2 and all elements as 5
print(typ4)
typ5=np.random.rand(4,4,6) # 4x4x6 array with random values between 0 and 1
print(typ5)
typ6=np.random.randint(1,100,size=(3,3)) # 3x3 array with random integers between 1 and 100
print(typ6)
typ7=np.identity(5) # 5x5 identity matrix
print(typ7)
# Repeating and reshaping arrays
rep1=np.array([1,2,3])  
r1=np.repeat(rep1,3)# repeats each element 3 times
print(r1) # output [1 1 1 2 2 2 3 3 3]

## COPYING ARRRAYS 
q=np.array([5,60,90])
w=q
w[0]=100
print(q) # q also changes because w is just a reference to q and to avoid this we use copy()
e=q.copy()
e[1]=200
print(q) # q remains unchanged
print("---------------------------")
print("___________________________")
### BASIC OPERATIONS ON ARRAYS
add=np.array([1,2,3])
sub=np.array([4,5,6])
print(add+sub) # element wise addition
print(sub-add) # element wise subtraction
print(add/2)
print(sub-4)
print(np.sin(add)) # element wise sine function
print(np.cos(sub)) # element wise cosine function