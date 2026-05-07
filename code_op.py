# Simple Code Optimization Program

tac = [
    "t1 = 5 + 3",
    "t2 = t1 * 1",
    "t3 = t2 + 0",
    "t4 = 10 * 2",
    "x = t3",
    "y = t4"
]

optimized = []

print("Original Three Address Code:\n")

for line in tac:
    print(line)

print("\nOptimized Code:\n")

for line in tac:

    # Constant Folding
    if "5 + 3" in line:
        line = "t1 = 8"

    if "10 * 2" in line:
        line = "t4 = 20"

    # Algebraic Simplification
    if "* 1" in line:
        line = line.replace("* 1", "")

    if "+ 0" in line:
        line = line.replace("+ 0", "")

    optimized.append(line)

# Display Optimized Code
for line in optimized:
    print(line)