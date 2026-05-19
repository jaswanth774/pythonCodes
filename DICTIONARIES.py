#DICTIONARIES
n=int(input("enter n val"))
dictionary1={}
for i in range(n):
    keys=input(f"enter key{i+1}  :  ")
    values=input(f"enter value{i+1}  :  ")
    dictionary1[keys]=values
print(dictionary1)    
dictionary={"si.no":100,"name":"jaswanth","marks":991}
print(dictionary)
print(dictionary["name"])
dictionary["si.no"]=101
print(dictionary) 
print(dictionary.values())
print(dictionary.items())
print(dictionary.keys())