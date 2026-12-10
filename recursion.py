# def fact(n):
#     if n<=1:
#         return n
#     return n*fact(n-1)
# print(fact(5))

# def fib(n):
#     if n<=1:
#         return n
#     return fib(n-1)+fib(n-2)

# for i in range(7):
#     print(fib(i))

# def reverse(word):
#     if len(word)<=1:
#         return word
#     return reverse(word[1:])+word[0]
# print(reverse("python"))

# def lar(n):
#     first=n[0]
#     second=n[0]
#     for num in n:
#         if num > first:
#             second=first
#             first=num
#         elif num>second and num!=first:
#             second=num
#     return second        
# print(lar([2,6,4,3,7]))


# Define a function named list_sum that takes a list of numbers as input
def list_sum(num_List):
    # Check if the length of the input list is 1
    if len(num_List) == 1:
        # If the list has only one element, return that element
        return num_List[0]
    else:
        # If the list has more than one element, return the sum of the first element
        # and the result of recursively calling the list_sum function on the rest of the list
        return num_List[0] + list_sum(num_List[1:])

# Print the result of calling the list_sum function with the input [2, 4, 5, 6, 7]
print(list_sum([2, 4, 5, 6, 7]))


    





