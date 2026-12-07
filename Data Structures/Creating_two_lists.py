# Exercise 1: List Creation using two lists

l1 = [2, 4, 6, 8, 10]
l2 = [5, 10, 15, 20, 25]

result = list()

odd_elements = l1[1::2]
print("Odd-index Element List:", odd_elements)

even_elements = l2[0::2]
print("Even-index Element List:", even_elements)

print("Final List")
result.extend(odd_elements)
result.extend(even_elements)
print(result)