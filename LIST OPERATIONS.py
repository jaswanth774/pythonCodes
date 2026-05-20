#LIST OPERATIONS
list=[10,20,30,40,50,1,5,99.79,2,3,4,3,4,2]
print(len(list))
"""for i in range(0,3):
    item=int(input(f"item.no{i+1}"))
    list.insert(i,item)
print(list)    
del list[0]
print(list) 
list.pop(0) 
print(list)  
list.remove(30)
print(list)  
#list.clear()"""
print(list)  
list.sort()
print(list)  
#list2=[]
#list2=list
#print(list2)  
#list2=list.copy()
#print(list2)  
#print(list[2:10])
print(list)  
#list.reverse()
#print(list)  
print(len(list))
list.remove(99.79)
print(list)  
unique=list(set(list))
print(unique)    