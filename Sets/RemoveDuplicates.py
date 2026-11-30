# Exercise 27: Remove Duplicates (Preserving Order)

# Write a Python program to remove duplicate values from a list while preserving the original order of first appearances.

code = [14, 78, 32, 25, 34, 32, 70, 78, 65, 65, 12, 14]

seen = set()
result = []

for c in code :
    if c not in seen :
        result.append(c)
        seen.add(c)

print(result)