# Write a Python program to create a histogram from a given list of integers.

def histogram(items):
    
    for n in items:
        output = ''  
        times = n    
        
        # Use a while loop to append '*' to the output string 'times' number of times.
        while times > 0:
            output += 'O '
            times = times - 1  
        
        # Print the resulting output string.
        print(output)

# Call the histogram function with a list of numbers and print the histogram.
histogram([2, 3, 6, 5])
