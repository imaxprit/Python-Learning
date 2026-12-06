# Exercise 14: Tuple Intersection

t1 = (1, 2, 3, 4, 5, 6)
t2 = (4, 5, 6, 7, 8, 9)

# Using set intersection
common = tuple(sorted(set(t1) & set(t2)))
print("Common elements:", common)

# Alternative: generator expression (order-preserving)
common_ordered = tuple(x for x in t1 if x in set(t2))
print("Common elements (ordered):", common_ordered)