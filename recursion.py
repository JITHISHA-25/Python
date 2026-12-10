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


# def list_sum(num_List):
#     if len(num_List) == 1:
#         return num_List[0]
#     else:
#         return num_List[0] + list_sum(num_List[1:])

# print(list_sum([2, 4, 5, 6, 7]))

def second_lar(num,first=None,second=None):
    if first is None:
        first=num[0]
        second=num[0]
    if len(num)==1:
        return second
    if num[1]>first:
        second=first
        first=num[1]
    elif num[1]>second and num[1]!=first:
        second=num[1]
    return  second_lar(num[1:],first,second)
print(second_lar([2,4,8,7]))
    
    


    





