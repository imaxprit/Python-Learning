# Write a Python program to display the current date and time.

import datetime

now = datetime.datetime.now()

print("----------------------------------------------")

print("Current date and time : ", now.strftime("%Y-%m-%d %H:%M:%S"))    ## Use the 'strftime' method to format the datetime object as a string with the desired format

print("----------------------------------------------")