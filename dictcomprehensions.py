# numbers = [1, 2, 3, 4]
# squares = {x: x * x for x in numbers}
# print(squares)

# squares = {x: x ** 2 for x in range(1, 6)}
# print(squares)

# names = ["Anu", "Binu", "Riya"]
# marks = [80, 90, 85]
# result = {names[i]: marks[i] for i in range(len(names))}
# print(result)

# numbers = [1, 2, 3, 4, 5, 6]
# even = {x: x * x for x in numbers if x % 2 == 0}
# print(even)

# result = {x: x**3 for x in range(1, 21)}
# print(result)

# text = "hello world"
# result = {v: text.count(v) for v in "aeiou" if v in text}
# print(result)

# words = ["hello", "python", "world"]
# result = {word: word[::-1] for word in words}
# print(result)

# data = [("a", 10), ("b", None), ("c", 30), ("d", None)]
# result = {k: v for k, v in data if v is not None}
# print(result)

# prices = {"Apple": 100, "Mango": 200, "Orange": 150}
# result = {item: price * 0.9 for item, price in prices.items()}
# print(result)

# data = {
#     "apple": 10,
#     "banana": 20,
#     "orange": 30,
#     "grapes": 40,
#     "elephant": 50
# }
# result = {k: v for k, v in data.items() if k[0].lower() in "aeiou"}
# print(result)

# numbers = [10, 20, 30, 40]
# result = {i: value for i, value in enumerate(numbers)}
# print(result)

# numbers = [-5, -2, 0, 3, 7]
# result = {x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero" for x in numbers}
# print(result)

# sentence = "python is easy and python is powerful"
# words = sentence.split()
# result = {word: words.count(word) for word in words}
# print(result)

# data = {"a": 10, "b": 20, "c": 10, "d": 30}
# result = {v: k for k, v in data.items() if list(data.values()).count(v) == 1}
# print(result)

# result = {x: x > 1 and all(x % i != 0 for i in range(2, x)) for x in range(1, 21)}
# print(result)

# numbers = [1, 2, 2, 3, 3, 3, 4]
# result = {x: numbers.count(x) for x in set(numbers)}
# print(result)

# result = {x: "Even" if x % 2 == 0 else "Odd" for x in range(1, 31)}
# print(result)

# keys = ["a", "b", "c"]
# values = [10, 20, 30]
# result = {keys[i]: values[i] for i in range(len(keys))} if len(keys) == len(values) else {}
# print(result)

# students = {
#     "Anu": 85,
#     "Riya": 35,
#     "Binu": 60,
#     "Meera": 25
# }
# result = {name: "Pass" if marks >= 40 else "Fail" for name, marks in students.items()}
# print(result)

n={"a":12,"b":"blue","c":45.5,"d":"green"}
result={k:v for k,v in n.items() if isinstance(v,str)}
print(result)
