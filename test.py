# students=[("Sneha",85),("Rahul",70),("Amit",90)]
# result=sorted(students,key=lambda x:x[0])
# print(result)

# d1={"banana":1,"cherry":2,"apple":3}
# result=sorted(d1.items(),key=lambda x:x[0])
# r=dict(result)
# print(r)
# s=[]
# # s.append("xory")
# # print(s)

# s.extend("xory")
# print(s)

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

def lar(n):
    first=n[0]
    for num in n:
        if num > first:
            first=num
    return first        

print(lar([2,6,4,3,7]))

    





