# Exercise 4: Count the occurrence of each element from a list

lst = [2, 5, 7, 9, 11, 5, 7, 9, 9, 2, 5, 3]

print("Original list:", lst)

count_dict = dict()
for item in lst :
    if item in count_dict :
        count_dict[item] += 1
    else :
        count_dict[item] = 1

print("Printing count of each item ", count_dict)