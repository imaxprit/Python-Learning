# Exercise 12: Tuple Filtering

# Write a Python program to filter a tuple and keep only the elements that satisfy a given condition, using both filter() and a list comprehension approach.

nums = (3, 14, 56, 78, 23, 87, 90, 51, 12)

# using filter

filtered_filter = tuple(filter(lambda x:x > 10, nums))
print("Using filter():", filtered_filter)

# using a generator expression

filtered_comp = tuple(x for x in nums if x > 10) 
print("Using comprehension:", filtered_comp)