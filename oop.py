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

# class A:
#     def greet(self):
#         print("Hello from A")
# class B:
#     def greet(self):
#         print("Hello from B")
# class C(A,B):
#     pass

# obj=C()
# obj.greet()
# print(C.__mro__)

#1
# class Student:
#     def __init__(self,name,age,marks):
#         self.name=name
#         self.age=age
#         self.marks=marks
#     def update(self,new_marks):
#         self.marks=new_marks

#     def display(self):
#         print(self.name,self.age,self.marks)
# s1=Student("Anu",21,85)
# s1.display()      
# s1.update(95)
# print("after updating marks")
# s1.display()      


#3
# class Car:
#     def __init__(self,brand,model,mileage):
#         self.brand=brand
#         self.model=model
#         self.mileage=mileage
#     def update(self,new_mileage):
#         self.mileage=new_mileage
#     def display(self):
#         print(self.brand,self.model,self.mileage)
# c1=Car("Tata","Tata Nexon",25)
# c1.display()
# c1.update(30)
# print("after updating")
# c1.display()           


#4
# class Animal:
#     def sound(self):
#         print("Animal is making sound")
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# d1=Dog()
# d1.sound()        


#6
# class Printer:
#     def printer(self):
#         print("Printing")
# class Scanner:
#     def scanner(self):
#         print("Scanning")
# class AllOneMachine(Printer,Scanner):
#     def machine(self):
#         print("AllMachine")
# a1=AllOneMachine()
# a1.printer()
# a1.scanner()
# a1.machine() 
# print(AllOneMachine.__mro__)



#5
# class Rectangle:
#     def __init__(self,l,b):
#         self.l=l
#         self.b=b
#     def area_calculations(self):
#         print(self.l*self.b)
#     def parameter_calculations(self):
#         print(2*(self.l+self.b))
# r1=Rectangle(2,3)
# r1.area_calculations()
# r1.parameter_calculations()

# class Bank:
#     def __init__(self,name,branch,pin):
#         self.name=name
#         self._branch=branch
#         self.__pin=pin
#     def get_pin(self):
#         return self.__pin
#     def change_pin(self,number):
#         if number>0:
#             self.__pin=number    


# b=Bank("KGB","Kerala",11)

# print(b._Bank__pin)
# print(b.get_pin())
# b.change_pin(4333)
# print(b.get_pin())


# class Emp:
#     def __init__(self,salary):
#         self.__salary=salary
#     @property
#     def salary(self):
#         return self.__salary
#     @salary.setter
#     def salary(self,amount):
#         if amount>0:
#             self.__salary=amount
# e=Emp(60)
# print(e.salary)
# e.salary=70
# print(e.salary)           

# class Audio:
#     def play(self):
#         print("audio")
# class Video:
#     def play(self):
#         print("audio")
# def play_media(media):
#         media.play()
# audio=Audio()
# video=Video()
# play_media(audio)
# play_media(video)     

# class Cat:
#     def sound(self):
#         print("sound")
# class Dog:
#     def sound(self):
#         print("soundd")
# def s_sound(animal):
#     animal.sound()
# c=Cat()
# d=Dog()
# s_sound(c)
# s_sound(d)


#16

# class InvalidAgeError(Exception):
#     pass

# def check_age(age):
#     if age < 18:
#         raise InvalidAgeError("Age must be 18 or above")
#     else:
#         print("Eligible")
# try:
#     age = int(input("Enter your age: "))
#     check_age(age)

# except InvalidAgeError :
#     print("Error:")


#10

# class Temperature:
#      def celsius_to_fahrenheit(self, celsius):
#         fahrenheit = (celsius * 9/5) + 32
#         print("Fahrenheit:", fahrenheit)

#      def fahrenheit_to_celsius(self, fahrenheit):
#         celsius = (fahrenheit - 32) * 5/9
#         print("Celsius:", celsius)


# t = Temperature()

# t.celsius_to_fahrenheit(37)
# t.fahrenheit_to_celsius(98.6)


#14
# class Vehicle:
#     def start(self):
#         print("Vehicle is starting")
# class Bike(Vehicle):
#     def start(self):
#         print("Bike is starting")
# v = Vehicle()
# b = Bike()
# v.start()
# b.start()    


from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.14*self.radius**2
class Square(Shape):
    def __init__(self,side):
        self.side=side
    def area(self):
        return self.side*self.side
    


s=Square(6)
c=Circle(5)
print(c.area())  
print(s.area())          























