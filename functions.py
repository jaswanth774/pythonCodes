#functions
"""
def add(a=2,b=3):
    c=a+b
    print(c)
add(a=2,b=3)
def add1(a,b):
    return a+b
result=add1(5,5)
print(result)
"""
#prime1
def prime(n=2):
   # n=int(input("enter n val"))
    count=0
    for i in range(1,n+1):
        if(n % i==0):
            count=count+1
    if(count==2):
        print(n,"is prime")
    else:
        print(n,"is not prime")
prime(n=2)                    
