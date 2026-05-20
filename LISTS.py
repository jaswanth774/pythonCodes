#LISTS
list1=[10,20,30,40,50]
print(list1)
"""list2=[]
n=int(input("enter n value"))
for i in range(n):
    item=int(input(f"enter item{i+1}"))
    list2.append(item)
print(list2)    """
list3=[1,2,3,4,5,2,2,3,4,5,1]
print(list3)
"""list4=[list1,list3]
print(list4)
print(list4[0])
print(list4[1])
list4=[list1[0],list3[0]]
print(list4)
list4=list1+list3
print(list4)
list3.extend(list1)
print(list3)
for item in list1:
    list3.append(item)
print(list3)    """
unique=list(set(list3))
print(unique)    