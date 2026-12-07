# numbers = [1, 2, 3, 4, 5]
# squares = [x * x for x in numbers]
# print(squares)

# squares = [x ** 2 for x in range(1, 101)]
# print(squares)

# text = "Hello PYTHON World"
# result = [x for x in text if x.isupper()]
# print(result)

# numbers = [[1, 2], [3, 4]]
# result = [x for sublist in numbers for x in sublist]
# print(result)

# numbers = [1, 2, 3, 4, 5, 6]
# result = [x ** 2 for x in numbers if x % 2 == 0]
# print(result)

# numbers = [1, 2, 3, 4, 5, 6]
# result = [x ** 2 if x % 2 == 0 else x for x in numbers]
# print(result)

# numbers = [1,2,3,4,5,6]
# result = [x ** 3 for x in numbers if x % 3 == 0]
# print(result)

# sentence = "An apple is on the orange table"
# result = [word for word in sentence.split() if word[0].lower() in "aeiou"]
# print(result)

# words = ["hello", "python", "world"]
# result = [word[::-1] for word in words]
# print(result)

# numbers = [10, None, 20, None, 30]
# result = [0 if x is None else x for x in numbers]
# print(result)

# data = [10, "hello", 20, 3.5, True, 30, "Python"]
# result = [x for x in data if type(x) == int]
# print(result)

# list1 = [1, 2]
# list2 = [3, 4]
# result = [(x, y) for x in list1 for y in list2]
# print(result)

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# result = [matrix[i][i] for i in range(len(matrix))]
# print(result)

# digits = [1, 2, 3, 4, 5]
# result = [x * 10 + y for x in digits for y in digits if x != y]
# print(result)

# ids = [1, 2, 3]
# names = ["Anu", "Riya", "Binu"]
# result = [{"id": i, "name": n} for i, n in zip(ids, names)]
# print(result)

# temperatures = [20, 35, 28, 40, 25]
# result = ["Hot" if x > 30 else "Cold" for x in temperatures]
# print(result)


numbers = [10, 20.5, 30, 40.5, 50]
result = [str(x) for x in numbers if type(x) == int]
print(result)