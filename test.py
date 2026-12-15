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

# def sortt(n):
#     for i in range(len(n)):
#         for j in range(i+1,len(n)):
#             if n[i]>n[j]:
#                 n[i],n[j]=n[j],n[i]
#     return n            
# print(sortt([1,8,5,6,4]))

# num=15
# for i in range(5,0,-1):
#     for j in range(i):
#         print(num,end=" ")
#         num=num-1
#     print()    

# num=[8,3,0,5,0,2,2,0]
# k=0
# for i in range(len(num)):
#     if num[i]!=0:
#         num[k],num[i]=num[i],num[k]
#         k=k+1
# print(num)    


a=[1,2,3,4]
b=[4,3,2,1]
# c=[]
# for i in range(len(a)):
#         c.append(a[i]+b[i])
# print(c)
c=[i+j for i,j in zip(a,b)]
print(c)


