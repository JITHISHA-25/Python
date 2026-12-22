# a=int(input("enter a number"))
# if a%2==0:
#     print("even")
# else:
#     print("odd")   
 

# a=int(input("enter a number"))
# if a<=1:
#     print("not prime number")
# else:    
#     for i in range(2,a):    
#         if a%i==0:
#                 print("not prime number")
#                 break
#     else:
#         print("prime number")    



# a=int(input("enter a number"))
# fact=1
# for i in range(1,a+1):
#     fact=fact*i
#     print(fact)


# def factorial(n):
#     if n<=1:
#         return 1
#     return n*factorial(n-1)
# print (factorial(5))


# a=1
# b=2
# c=a+b
# for i in range(3,c):
#     print(c)


# def fibonacci_recursive(n):
#     if n <= 1:
#         return n
#     return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)
# for i in range(7):
#     print(fibonacci_recursive(i))


# a=int(input("enter a number"))
# r=0
# while a>0:
#     c=a%10
#     r=r*10+c
#     a=a//10
# print(r)


# a=int(input("enter a number"))
# r=0
# b=a
# while a>0:
#     c=a%10
#     r=r*10+c
#     a=a//10
# if r == b:
#     print("palindrome")
# else:
#     print("not Palindrome")    

# a=int(input("enter a number"))
# r=0
# while a>0:
#     c=a%10
#     r=r+c
#     a=a//10
# print(r)

# a=int(input("enter a number"))

# t=0
# b=a
# n=len(str(a))

# while a>0:
#     c=a%10
#     t=t+c**n
#     a=a//10
# if t==b:
#     print("amstrong")
# else:
#     print("not amstrong")  
# 
# 
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# gcd = 1
# for i in range(1, min(a, b) + 1):
#     if a % i == 0 and b % i == 0:
#         gcd = i
# print("GCD:", gcd)      




# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# gcd = 1
# for i in range(1, min(a, b) + 1):
#     if a % i == 0 and b % i == 0:
#         gcd = i
# lcm = (a * b) // gcd
# print("GCD:", gcd)
# print("LCM:", lcm)

#string

# s=input("enter a string:")
# rev=""
# for i in s:
#     rev=i+rev
# print(rev)    


# s = input("Enter a string: ")
# rev = ""
# for i in s:
#     rev = i + rev
# if s == rev:
#     print("Palindrome")
# else:
#     print("Not palindrome")


# s = input("Enter a string: ")

# vowels = 0
# consonants = 0

# for i in s.lower():
#     if i in "aeiou":
#         vowels += 1
#     elif i.isalpha():
#         consonants += 1

# print("Vowels:", vowels)
# print("Consonants:", consonants)


# s = input("Enter a string: ")

# d = {}

# for i in s:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1

# print(d)


# s = input("Enter a string: ")

# d = {}

# for i in s:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1

# for i in d:
#     if d[i] > 1:
#         print(i)



# s = input("Enter a string: ")
# result = ""
# for i in s:
#     if i != " ":
#         result += i
# print(result)

# s = input("Enter a string: ")

# for i in s:
#     if s.count(i) == 1:
#         print(i)
#         break

# s1 = input("Enter first string: ")
# s2 = input("Enter second string: ")

# if sorted(s1) == sorted(s2):
#     print("Anagram")
# else:
#     print("Not anagram")


# s = input("Enter a sentence: ")

# words = s.split()

# print("Number of words:", len(words))


# s = input("Enter a sentence: ")
# result = s.title()
# print(result)


#list and dictionary

# a = [10, 25, 5, 40, 15]

# largest = a[0]
# smallest = a[0]

# for i in a:
#     if i > largest:
#         largest = i

#     if i < smallest:
#         smallest = i

# print("Largest:", largest)
# print("Smallest:", smallest)


# a = [10, 20, 30, 40, 50]
# a.sort()
# print(a[-2])

# a = [1, 2, 2, 3, 4, 4, 5]

# result = []

# for i in a:
#     if i not in result:
#         result.append(i)

# print(result)


# a=[10,20,30,40,25]
# for i in range(len(a)):
#     for j in range(i+1,len(a)):
#         if a[i]>a[j]:
#             a[i],a[j]=a[j],a[i]
# print(a)            


# a = [10, 20, 30, 40]

# total = 0

# for i in a:
#     total = total + i

# print(total)


# a = [1, 2, 3, 4]
# b = [3, 4, 5, 6]
# result=[]
# for i in a:
#     if i in b and i not in result:
#         result.append(i)
# print(result) 


# a = [1, 2, 3]
# b = [4, 5, 6]

# result = a + b

# print(result)


# a = [1, 2, 2, 3, 3, 3]

# d = {}

# for i in a:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1

# print(d)


# a = [1, 2, 3, 5, 7]

# result = []

# for i in range(min(a), max(a) + 1):
#     if i not in a:
#         result.append(i)

# print(result)


# a = [1, 2, 3, 4, 5, 6]

# even = []
# odd = []

# for i in a:
#     if i % 2 == 0:
#         even.append(i)
#     else:
#         odd.append(i)

# print("Even:", even)
# print("Odd:", odd)


#oops
# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Marks:", self.marks)

# s1 = Student("Anu", 21, 90)
# s1.display()


# class Rectangle:
#     def __init__(self, length, breadth):
#         self.length = length
#         self.breadth = breadth

#     def area(self):
#         return self.length * self.breadth

#     def perimeter(self):
#         return 2 * (self.length + self.breadth)

# r = Rectangle(10, 5)

# print("Area:", r.area())
# print("Perimeter:", r.perimeter())

# class BankAccount:
#     def __init__(self, balance):
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print("Deposited:", amount)

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print("Withdrawn:", amount)
#         else:
#             print("Insufficient balance")

#     def check_balance(self):
#         print("Balance:", self.balance)


# b = BankAccount(5000)
# b.deposit(1000)
# b.withdraw(2000)
# b.check_balance()


# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price

#     def discount(self, percentage):
#         final_price = self.price - (self.price * percentage / 100)
#         return final_price

# p = Product("Laptop", 50000)

# print("Final price:", p.discount(10))


# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def calculate_salary(self, bonus):
#         return self.salary + bonus

# e = Employee("Anu", 25000)

# print(e.calculate_salary(5000))


# class Person:
#     def __init__(self, name):
#         self.name = name

#     def display(self):
#         print("Name:", self.name)


# class Employee(Person):
#     def show(self, salary):
#         print("Salary:", salary)


# e = Employee("Anu")
# e.display()
# e.show(30000)

# class Animal:
#     def eat(self):
#         print("Animal eats")


# class Dog(Animal):
#     def bark(self):
#         print("Dog barks")


# class Puppy(Dog):
#     def play(self):
#         print("Puppy plays")


# p = Puppy()
# p.eat()
# p.bark()
# p.play()


# class Father:
#     def father_property(self):
#         print("Father property")


# class Mother:
#     def mother_property(self):
#         print("Mother property")


# class Child(Father, Mother):
#     def own_property(self):
#         print("Child property")


# c = Child()
# c.father_property()
# c.mother_property()
# c.own_property()


# class Vehicle:
#     def start(self):
#         print("Vehicle started")


# class Car(Vehicle):
#     def drive(self):
#         print("Car is driving")


# class Bike(Vehicle):
#     def ride(self):
#         print("Bike is riding")


# c = Car()
# b = Bike()

# c.start()
# c.drive()

# b.start()
# b.ride()



# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount

#     def get_balance(self):
#         return self.__balance


# b = BankAccount(5000)
# b.deposit(1000)

# print(b.get_balance())


# class Vehicle:
#     def start(self):
#         print("Vehicle starts")


# class Bike(Vehicle):
#     def start(self):
#         print("Bike starts with a self-start button")


# v = Vehicle()
# b = Bike()

# v.start()
# b.start()


from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

c = Circle(5)
r = Rectangle(10, 5)
print(c.area())
print(r.area())