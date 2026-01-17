import numpy as np
soln=np.ones([5,5])
print(soln)
for j in range(1,4):
    for i in range(1,4):
        if j==2 and i==2:
            soln[j,i]=9
        else:
            soln[j,i]=0
print(soln)
###### OR ######
soln2=np.ones([5,5])
soln2[1:4,1:4]=0
soln2[2,2]=9
print(soln2)
