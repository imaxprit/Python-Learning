# Exercise 5: Paired Elements from Two Lists as a Set

first_list = [2, 3, 4, 5, 6]
second_list = [4, 9, 16, 25, 36]

print("First List:", first_list)
print("Second List:", second_list)

result = zip(first_list, second_list)

# print(result) // it is an object type

result_set = set(result)

print(result_set)