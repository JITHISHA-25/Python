
# numbers = {10, 20, 30, 40, 20}

# print(numbers)
# numbers.add(50)
# print(numbers)
# numbers.update([60, 70, 80])
# print(numbers)
# numbers.remove(20)
# print(numbers)

# numbers.pop()
# print(numbers)
# print(len(numbers))
s1={1, 2, 3, 4, 5}
s2={4, 5, 6, 7, 8}

print(s1.union(s2))
print(s1 | s2)
print( s1 & s2)

print( s1 - s2)

# # 11. Symmetric difference - elements not common
# print("Symmetric Difference:",
#       s1.symmetric_difference(s2))
# print("Using ^:", s1 ^ s2)

# # 12. Subset
# print("Is subset:", {1, 2}.issubset(set1))

# # 13. Superset
# print("Is superset:", set1.issuperset({1, 2}))

# # 14. Disjoint - checks whether sets have no common elements
# print("Are disjoint:", set1.isdisjoint({7, 8}))

# # 15. Copy
# new_set = set1.copy()
# print("Copied set:", new_set)

# # 16. Looping through set
# for item in set1:
#     print(item)

# # 17. Clearing all elements
# new_set.clear()
# print("After clear:", new_set)

# # 18. Deleting a set
# del new_set
