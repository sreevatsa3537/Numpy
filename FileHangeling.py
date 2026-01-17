import numpy as np
filedata=np.genfromtxt('data.txt',delimiter=',').astype('int32') # loading data from txt file in int32 format
print(filedata)
print("______________________________________________________________________")
## Boolean masking and Advanced indexing
o=filedata[filedata>50] # this works because we can index unsing lists in numpy arrays
print(o)
a=np.array([1,2,3,4,5,6,7,8,9])
b=a[[0,2,5]] # accessing elements at index 0,2 and 5
print(b) 
print(np.any(filedata>50,axis=0)) # checks if any value is greater than 50
print(np.all(filedata>50,axis=0)) # checks if all values are greater than 50
## Here axis 0 means column wise operation if axis=1 then row wise operation