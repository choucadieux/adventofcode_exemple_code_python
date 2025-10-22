# Problem: Advent of Code - Day 3
# Goal:
#   Move a point through a maze following given rules.

# Note:
#   Only Part 1 is implemented; Part 2 is not yet completed.

## Standard Imports
# -----------------
import numpy as np

## Read input data
# ----------------
with open("data.txt", "r") as f:
    data = f.read()

## Part 1 
# ------- 

# ---- Data initialization
number = 0      # Counter (not used in code, placeholder)
pos = [         # Possible movement directions: up, right, down, left
    {"y": -1, "x": 0},
    {"y": 0, "x": 1},
    {"y": 1, "x": 0},
    {"y": 0, "x": -1},
]
changment = 0   # Number of direction changes

# ---- Formatting
data = data.replace(" ", "")   # Remove spaces
data = data.split("\n")        # Split all lines
data_correct = list()          # To store data in correct format

# ---- Convert input into a 2D array
for i in range(len(data)):
    data_correct.append(list(data[i]))

table = np.array(data_correct)   # Create numpy array for processing

# ---- Initial position of the character
b = np.where(table == "^")
y = int(b[0].item())
x = int(b[1].item())

# ---- Move through the maze until exiting
while True:    
    # Mark current position with "X" (not strictly necessary)
    table[y, x] = "X"    

    # Determine current movement direction
    change = pos[changment % 4]
    tmp_x = x + change["x"]
    tmp_y = y + change["y"]
    
    # Check if character has exited the maze
    if not (0 <= tmp_x < table.shape[1]) or not (0 <= tmp_y < table.shape[0]):
        break

    # If next position is a wall, change direction
    if table[tmp_y, tmp_x] == "#":
        changment += 1
    # If no wall, move forward
    else: 
        x = tmp_x
        y = tmp_y

# ---- Save the resulting maze for visualization
np.savetxt("result.txt", table, delimiter="", fmt="%s")

# ---- Count the number of visited positions
result = np.where(table == "X")
print(len(result[0]))
