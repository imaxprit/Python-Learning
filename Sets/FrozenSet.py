# Exercise 25: Frozen Set

fs = frozenset([1, 2, 3, 4, 5])

print("frozenset:", fs)

print("Intersection with {3, 4, 5, 6}:", fs.intersection({3, 4, 5, 6}))

try :
    fs.add(6)
except AttributeError as e:
    print("Error", e)