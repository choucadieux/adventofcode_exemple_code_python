# Problem: Advent of Code - Day 1
# Goal:
#   Split the document into two columns and process them.

## Variable Initialization
# ------------------------
list1 = list()    # Column 1
list2 = list()    # Column 2

## Importation data
# -----------------
with open("data.txt", "r") as f:  # Read data from file
    for i in f.readlines():       # Read each line
        number1, number2 = i.split("   ")    # Split each line into two numbers
        
        list1.append(int(number1))     # Add number to column 1
        list2.append(int(number2))     # Add number to column 2       

## Sort data in ascending order
# -----------------------------
list1.sort()
list2.sort()

## Problem 1
# -----------
#
# Goal:
#   Calculate the sum of absolute differences between the two columns.

sum1 = 0                        # Initialize total for problem 1
for i, j in zip(list1, list2):  # Iterate over both columns at once
    diff = abs(i - j)           # Compute absolute difference
    sum1 += diff                # Add difference to the total sum
    
"""
Reduction du code
sum1 = sum(abs(i - j) for i, j in zip(list1, list2))
"""

# Display result
print(f"The result of the first part of the problem: {sum1}")
        

## Problem 2
# -----------
#
# Goal:
#   For each number in the first column, multiply it by
#   the number of times it appears in the second column,
#   then add all those products together.

sum2 = 0                      # Initialize total for problem 2
for i in list1:               # Iterate through each element in column 1
    count = len(list(filter(lambda x: x == i, list2)))  # Count occurrences in column 2
    sum2 += count * i                                   # Add to total
 
# Display result
print(f"The result of the seconde part of the problem : {sum2}")