#tuples
tuple1=(1,2,3,2,1)
temp=list(tuple1)
temp.append(100)
tuple1=temp
print(temp)
print(tuple1.count(2))
print(len(tuple1))
print(tuple1.index(2))

