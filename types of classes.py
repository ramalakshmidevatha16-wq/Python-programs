class Student:
    def __init__(self):   
        self.name = 'Rama'
        self.age = 18
        self.marks = 80
        
    def talk(self):
        print("Hello I am:", self.name)
        print("My Age is:", self.age)
        print("My Marks are:", self.marks)
        
s = Student()
s.talk()
