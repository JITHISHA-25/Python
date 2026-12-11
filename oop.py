# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     def display_details(self):
#         print(self.name)
#         print(self.age)
# student1=Student("Sneha",2)
# student1.display_details() 

# class Area:
#     shape="rectangle"
#     def __init__(self,l,b):
#         self.l=l
#         self.b=b
#     def rarea(self):
#         return self.l*self.b
# area1=Area(6,4)
# print(area1.rarea())
# print(area1.shape)

# class Parent:
#     def __init__(self,name):
#         self.name=name
#     def display(self):
#         print(f"{self.name}")
# class Child(Parent):
#     def __init__(self,name,age):
#         super().__init__(name)
#         self.age=age
#     def display(self):
#         super().display()           
#         print(f"{self.name} {self.age}")
# obj=Child("sneha",45)
# obj.display()   

# class Animal:
#     def __init__(self,name):
#         self.name=name
#     def display(self):
#         print(self.name)
# class Dog(Animal):
#     def __init__(self,name,sound):
#         super().__init__(name)
#         self.sound=sound
#     def display(self):
#         super().display()
#         print(self.name ,self.sound)
# obj=Dog("Dog","barking")
# obj.display()                        

class A:
    def greet(self):
        print("Hello from A")
class B:
    def greet(self):
        print("Hello from B")
class C(A,B):
    pass

obj=C()
obj.greet()
print(C.__mro__)








