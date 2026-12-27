# Write a Python program to calculate the distance between the points (x1, y1) and (x2, y2).

import math

# coordinates of the first point (p1) as a list

p1 = [4, 0]

# coordinates of the second point (p2) as a list

p2 = [6, 6]

# calculating the distance between given coordinates p1 and p2 using distance formula

distance = math.sqrt(((p1[0]-p2[0])**2) + ((p1[1] - p2[1])**2))


print("Distance is ", round(distance, 3))
