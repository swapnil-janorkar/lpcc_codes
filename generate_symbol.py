# Symbol Table, Literal Table and Pool Table Generator

symbol_table = {}
literal_table = []
pool_table = [0]

lc = 0

code = [
    "START 100",
    "MOVER AREG ='5'",
    "ADD BREG ='1'",
    "LOOP SUB AREG ='1'",
    "MOVEM AREG RESULT",
    "LTORG",
    "RESULT DS 1",
    "END"
]

for line in code:

    words = line.split()

    # START
    if words[0] == "START":
        lc = int(words[1])

    # Label Handling
    elif len(words) == 4:

        symbol_table[words[0]] = lc

        operand = words[3]

        if operand.startswith("="):
            literal_table.append([operand, None])

        lc += 1

    # LTORG or END
    elif words[0] in ["LTORG", "END"]:

        for i in range(pool_table[-1], len(literal_table)):
            literal_table[i][1] = lc
            lc += 1

        pool_table.append(len(literal_table))

    # DS Statement
    elif "DS" in words:

        symbol_table[words[0]] = lc
        lc += int(words[2])

    # Normal Instructions
    else:

        operand = words[2]

        if operand.startswith("="):
            literal_table.append([operand, None])

        lc += 1


# OUTPUT

print("\nSYMBOL TABLE")
print("Symbol\tAddress")

for s in symbol_table:
    print(s, "\t", symbol_table[s])

print("\nLITERAL TABLE")
print("Index\tLiteral\tAddress")

for i, l in enumerate(literal_table):
    print(i, "\t", l[0], "\t", l[1])

print("\nPOOL TABLE")
print(pool_table)