# Problem: Advent of Code - Day 3
# Goal:
#   Use regular expressions (REGEX) to find specific terms or patterns within the input data.


## Standard importation
# ---------------------
import re

## Importation data
# -----------------
with open("data.txt", "r") as f:
    data = f.read()

## Part 1 
# -------
#
# Goal:
#   Find all valid "mul(X,Y)" operations in the text and compute their sum.

# Search for "mul(number, number)" patterns
pattern = r"mul\((\d+),(\d+)\)"
match = re.findall(pattern, data)

# Method 1: Classic loop
sums = 0                           
for i in match:
    sums += int(i[0]) * int(i[1])

# Method 2: Using a generator expression with tuple indexing
sums = sum(int(x[0]) * int(x[1]) for x in match)

# Method 3: Cleaner unpacking version
sums = sum(int(x) * int(y) for x, y in match)

print(f"The result of the first part of the problem: {sums}")


## Part 2 
# -------
# Goal:
#   Handle conditional instructions:
#   - Only perform multiplications when "do()" is active.
#   - Ignore all "mul()" after "don't()" until a new "do()" appears.

# Search for both "mul()" and control commands "do()" / "don't()"
pattern = r"mul\((\d+),(\d+)\)|(do|don't)\(\)"
match = re.findall(pattern, data)

# Helper function to skip instructions until the next "do()"
def don_t(match, i):
    while (i < len(match)) and (match[i][2] != "do"):
        i += 1
    return i

# Compute conditional sum
sum2 = 0
i = 0
while i < len(match):
    # If current element is a valid "mul", apply multiplication
    if match[i][0] != "":
        sum2 += int(match[i][0]) * int(match[i][1])

    # If a "don't()" is found, skip until the next "do()"
    if match[i][2] == "don't":
        i = don_t(match, i)

    i += 1

# Display the final result
print(f"The result of the seconde part of the problem : {sum2}")
