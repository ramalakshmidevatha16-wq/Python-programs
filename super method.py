class P:
    def m1(self):
        print("Parent method")
class C(P):
    def m2(self):
        super().m1()
        print("Child method")
c=C()
c.m1()
    