# Write a Python program that calculates the area of a circle based on the radius entered by the user.

from math import pi

rad = float(input("Enter radius : "))

area = pi * rad * rad 

print("Area of Circle is : ", round(area, 2))

