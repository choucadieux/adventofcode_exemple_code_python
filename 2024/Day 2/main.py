# Problem: Advent of Code - Day 2
# Goal:
#   Analyze reports containing levels and determine which are "safe"
#   based on monotonicity and difference constraints.


## Variable Initialization
# ------------------------
list1 = list()
value = 0

## Importation data
# -----------------
with open("data.txt", "r") as f:
    data = f.readlines()

# Check if a given report is safe
# -------------------------------
def is_safe(levels):
    # Compute pairwise differences between consecutive levels
    differs = [a - b for a, b in zip(levels, levels[1:])]

    # Check if the sequence is strictly increasing or strictly decreasing
    is_monotonic = all(i > 0 for i in differs) or all(i < 0 for i in differs)

    # Check that all differences are within the allowed range (1 to 3)
    is_in_range = all(0 < abs(i) <= 3 for i in differs)

    # Return True only if both conditions are met
    if is_monotonic and is_in_range:
        return True
    
    return False

## Part 1
# -------
#
# Goal:
#   Count how many reports are safe
def part1(data):
    safe = 0
    for report in data:
        # Convert each line into a list of integers
        levels = [*map(int, report.split())]

        # Increment counter if report passes safety check
        if is_safe(levels):
            safe += 1
    return safe

## Part 2
# -------
#
# Goal:
#   Count how many reports can be made safe by removing one level
def part2(data):
    safe = 0
    for report in data:
        levels = [*map(int, report.split())]

        # If already safe, count it
        if is_safe(levels):
            safe += 1
        else:
            # Try removing each level once and check again
            for i in range(len(levels)):
                tolerated_levels = levels[:i] + levels[i + 1 :]
                if is_safe(tolerated_levels):
                    safe += 1
                    break
    return safe

# ----------------------------
# Run both parts and display results
# ----------------------------
safe1 = part1(data)
safe2 = part2(data)

print(f"The result of the first part of the problem: {safe1}")
print(f"The result of the seconde part of the problem : {safe2}")
