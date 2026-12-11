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

def sortt(n):
    for i in range(len(n)):
        for j in range(i+1,len(n)):
            if n[i]>n[j]:
                n[i],n[j]=n[j],n[i]
    return n            
print(sortt([1,8,5,6,4]))


