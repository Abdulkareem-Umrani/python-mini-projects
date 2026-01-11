class Student:
    def __init__(self, name, age):
        
        self.name = name  
        self.age = age

    def introduce(self):
        
        print(f"My name is {self.name} and I am {self.age} years old.")


student1 = Student("Abdulkareem ", 20)
student1.introduce()
std2 = Student("Ali ",15)
std2.introduce()
