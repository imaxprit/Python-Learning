# Exercise 29: Set of Tuples

coords = {(1, 2), (3, 4), (5, 6)}
print("Set of tuples:", coords)

try:
    bad_set = {[1, 2], [3, 4]}
except TypeError as e:
    print("Error:", e)