class Test:
    def  m1(self):
        print("NO arg method")
    def m1(self,a):
        print("one arg method")
    def m1(self,a,b):
        print("Two arg method")
t=Test()
t.m1(10,20)