n=5
#######################
for i in range(n):
    for j in range(n):
        if(i==0 or i==n-1 or j==0 or j==n-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")    
    print()
######################
print()

for i in range(1,n+1):
    for j in range(1,n+1):
        if j==1 or i==n or i==j:
            print("*",end=" ") 
        else:
            print(" ",end=" ") 
    print() 


print()
for i in range(1,n+1):
    for s in range(n-i):
        print(" ",end=" ")
    for j in range(i):
        print("*",end=" ")
    print()     
