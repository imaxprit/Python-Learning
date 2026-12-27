# Write a Python program to compute the future value of a specified principal amount, rate of interest, and number of years.

# define the principal amount 
amt = 10000

# define annual interest rate as a percentage
int = 3.5

# define number of years
years = 7

# calculating the future value of the investment using the compound interest formula.

future_value = amt * ((1 + (0.01 * int)) ** years)

print("Amount is : Rs.",round(future_value, 2))
