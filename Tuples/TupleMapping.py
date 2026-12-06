# Exercise 13: Tuple Mapping

nums = (1, 2, 3, 4, 5, 6)

def square(n) :
    return n * n

# using map

squared_map = tuple(map(square, nums))
print("Using map():", squared_map)


