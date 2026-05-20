#duckTyping
class A:
    def show(self):
        print("i am in class A")
class B:
    def display(self,a1):
        a1.show()

        print("i am in claass b")
a1=A()
b1=B()
b1.display(a1)        