# sets
set = {1, 2, 3, 4, 5,5,5}
print(set)
set2= {4, 5, 6, 7, 8}
# union
print(set.union(set2))
# intersection
print(set.intersection(set2))
for i in set:
    print(i)

print("set2 is subset of set1:",set2.issubset(set))
