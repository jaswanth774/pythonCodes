#Inheritanceś
class A:
    def __init__(self):
        print("iam in class A")
    def fun1(self):
        print("i am in function 1")    
class B():
    def __init__(self):
        print("i am in class B")
        super().__init__()          # To access super class variables in sub class we need to use super() keyword
    def fun1(self):
        print(" i am in function 2") 
        super().fun1()   
class C(A,B):
    def __init__(self):
        print("i am in class C")
        super().__init__()          
    def fun1(self):
        print("i a m in functionn 3")
        super().fun1()        
b1=C()    
b1.fun1()            