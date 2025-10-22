import numpy as np

# ----------------------------
# Read input data from file
# ----------------------------
with open("data.txt", "r") as f:
    data = f.read()

## Part 1 
# ------- 
number = 0

# ---- Formatting
# Remove spaces and split lines
data = data.replace(" ", "")
data = data.split("\n")
data_correct = list()

# Words to search for
XMAS = "XMAS"
SAMX = "SAMX"

# ---- Build 2D array (matrix)
for i in range(len(data)):
    data_correct.append(list(data[i]))

table = np.array(data_correct)

# ---- Search by row
sums_line = 0
for i in range(table.shape[0]):
    inter = table[i, :]
    
    for j in range(inter.shape[0] - 3):
        word = "".join([inter[j], inter[j + 1], inter[j + 2], inter[j + 3]])
        if word in (XMAS, SAMX):
            sums_line += 1

# ---- Search by column
sums_col = 0
for i in range(table.shape[1]):
    inter = table[:, i]
    
    for j in range(inter.shape[0] - 3):
        word = "".join([inter[j], inter[j + 1], inter[j + 2], inter[j + 3]])
        if word in (XMAS, SAMX):
            sums_col += 1

# ---- Search along the main diagonal
sums_diago_prince = 0
for i in range(table.shape[0] - 3):
    for j in range(table.shape[1] - 3):
        word = "".join([
            table[i, j], table[i + 1, j + 1],
            table[i + 2, j + 2], table[i + 3, j + 3]
        ])
        if word in (XMAS, SAMX):
            sums_diago_prince += 1

# ---- Search along the secondary diagonal
sums_diago_second = 0
for i in range(3, table.shape[0]):
    for j in range(table.shape[1] - 3):
        word = "".join([
            table[i, j], table[i - 1, j + 1],
            table[i - 2, j + 2], table[i - 3, j + 3]
        ])
        if word in (XMAS, SAMX):
            sums_diago_second += 1

###############################################################################
## Part 2
# -------
# Goal:
#   Detect specific letter patterns shaped like an X in the grid.

# All possible "X" pattern combinations to check
possibility = ["MSAMS", "MMASS", "SMASM", "SSAMM"]

sums = 0
for i in range(table.shape[0] - 2):
    for j in range(table.shape[1] - 2):
        letters = [
            table[i, j], table[i + 2, j],
            table[i + 1, j + 1],
            table[i, j + 2], table[i + 2, j + 2]
        ]
        word = "".join(letters)
        
        sums += word in possibility

# ---- Optimized version using a set (faster lookup)
possibility = {"MSAMS", "MMASS", "SMASM", "SSAMM"}  # set is faster than list

# Extracts the 5-letter X-shaped word from the 3x3 submatrix
def extract_word(table, i, j):
    return "".join([
        table[i, j], 
        table[i + 2, j],
        table[i + 1, j + 1],
        table[i, j + 2], 
        table[i + 2, j + 2]
    ])

# ---- Sum all matches for X patterns
sums2 = sum(
    extract_word(table, i, j) in possibility
    for i in range(table.shape[0] - 2)
    for j in range(table.shape[1] - 2)
)

# Display final result
print(sums2)
