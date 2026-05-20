# list comprehensions
mylist=['jaswanth','jayanandan','mahendra giri','janardhan']
#newlist=[]
#for i in mylist:
#    newlist.append(i)
#print(newlist)  
  
newlist=[i for i in mylist]
print(newlist) 
mylist=[1,2,3,4,5,6,7,8,9,10]
newlist=[n for n in mylist if n%2==0]
print(newlist) 
n=5
newlist=[int(input("enter val")) for _ in range(n)]
print(newlist) 


list1=['A','B','C','D']
list2=["Apple","Bat","Cat","Dog"]
print(list(zip(list1,list2)))
mydict={l1:l2 for l1,l2 in zip(list1,list2)}
print(mydict)
n=5
newdict={int(input("enter s.no:")):input("enter name:") for _ in range(n)}
print(newdict)

mylist=[1,1,1,2,2,3,3,3,4,4,5,6,2,3,7,8]
myset=set(mylist)
print(myset)
newset={int(input("enter vals")) for _ in range(5)}
print(newset)
