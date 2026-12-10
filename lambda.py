# square=lambda n:n*n
# print(square(5))

# add=lambda x,y:x+y
# print(add(5,6))

# numbers = [1, 2, 3, 4, 5]
# result = list(map(lambda x: x * 2, numbers))
# print(result)

# numbers = [1, 2, 3, 4, 5, 6]
# result = list(filter(lambda x: x % 2 == 0, numbers))
# print(result)
# only even numbers will be printed

# numbers = [2, 4, 6, 8, 10]
# result = list(filter(lambda x: x > 5, numbers))
# print(result)


# difference = lambda a, b: abs(a - b)
# print(difference(10, 4)) 

# numbers=[1, 2, 3, 4, 5]
# result=list(map(lambda x:str(x),numbers))
# print(result)

# area=lambda b,h:0.5*b*h
# print(area(5,10))

# numbers=[20,25,30,33,45,55]
# result=list(filter(lambda x:x%10==5,numbers))
# print(result)

# products = [("Pen", 20), ("Book", 50), ("Pencil", 10), ("Bag", 100)]
# result=sorted(products,key=lambda x:x[1])
# print(result)

# check=lambda a:'a' in a
# print(check('apple'))
# print(check('book'))

# result=lambda x,y,z:x*y*z
# print(result(2,3,4))

# words = ["madam", "hello", "level", "python", "radar", "world"]
# result = list(filter(lambda x: x == x[::-1], words))
# print(result)

# numbers = [5, 10, 15, 20, 25]
# result = list(map(lambda x: x + 10, numbers))
# print(result)

# check = lambda x: 10 <= x <= 50
# print(check(30))
# print(check(60))

# from functools import reduce
# numbers = [2, 3, 4, 5]
# result = reduce(lambda x, y: x * y, numbers)
# print(result)

# words = ["python", "django", "java", "react"]
# result = list(map(lambda x: x.capitalize(), words))
# print(result)

# numbers = [2, 3, 4, 5, 6, 7, 8, 9, 11]
# result = list(filter(lambda n: n > 1 and all(n % i != 0 for i in range(2, n)), numbers))
# print(result)

# prices = [100, 250, 500, 750, 1000]
# result = list(map(lambda x: "₹" + str(x), prices))
# print(result)