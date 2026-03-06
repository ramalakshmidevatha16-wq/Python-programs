class A:
    def m1(self):
        print("this function is in A")
class B(A):
    def m2(self):
        print("This function is in B")
class C(A):
    def m3(self):
        print("This function is in C")
class D(B,C):
    def m4(self):
        print("This function is in D")
d=D()
d.m1()
d.m2()
d.m3()
d.m4()