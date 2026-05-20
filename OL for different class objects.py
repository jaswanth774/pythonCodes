# operator overloading
# in this code we have to add/sutract objects by usin operations overloading
# to use operator overloading for different clases we can also use isinstance(self,other) in IF condition
class A():
    def __init__(self,m1,m2):
        self.m1=m1
        self.m2=m2
    def __add__(self,other):
        n1=self.m1+other.b1
        n2=self.m1+other.b2
        return f"{n1},{n2}"
    def __mul__(self,other):
        c1=self.m1*other.b2
        c2=self.m1*other.b2
        return f"{c1},{c2}"
class B():
    def __init__(self,b1,b2):
        self.b1=b1
        self.b2=b2       
a1=A(2,2)   
b1=B(3,3)  
a3=a1+b1
print(a3)
a3=a1*b1
print(a3)