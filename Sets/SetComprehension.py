# Exercise 26: Set Comprehension

# Write a Python program to generate a set of squares of all even numbers from 1 to 20 using a set comprehension in a single line.

squares_of_evens = {x ** 2 for x in range(1, 21) if x % 2 == 0}

print(squares_of_evens)

print("Sorted Ans:", sorted(squares_of_evens))