s1={1,2,3,4,5,6,7,8,8,8,9}
s2={12,45,23,43,6,7,68,989,2,1,0}


print("The all elements of given sets are ", s1.union(s2))
print("The common elements of given sets are ", s1.intersection(s2))
# print(s1.intersection_update(s2), "now printing the sets s1 after intersection update ", s1)

print(s1.difference(s2))

# print(s1.difference_update(s2))

print("The sets are disjoint: ", s1.isdisjoint(s2))