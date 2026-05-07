# Two Pass Macro Processor

mnt = {}       # Macro Name Table
mdt = []       # Macro Definition Table

code = [
    "MACRO",
    "INCR &ARG1,&ARG2",
    "LDA &ARG1",
    "ADD &ARG2",
    "STA &ARG1",
    "MEND",
    "START",
    "INCR NUM1,NUM2",
    "END"
]

# ---------------- PASS 1 ----------------

i = 0

while i < len(code):

    line = code[i]

    # Detect MACRO
    if line == "MACRO":

        i += 1

        header = code[i].split()

        macro_name = header[0]

        arguments = header[1].split(",")

        # Store in MNT
        mnt[macro_name] = len(mdt)

        # Store macro body in MDT
        i += 1

        while code[i] != "MEND":
            mdt.append(code[i])
            i += 1

        mdt.append("MEND")

    i += 1


# ---------------- PASS 2 ----------------

print("\nEXPANDED CODE:\n")

i = 0

while i < len(code):

    line = code[i]

    words = line.split()

    # Skip macro definition part
    if line == "MACRO":

        while code[i] != "MEND":
            i += 1

    # Macro Call
    elif len(words) > 0 and words[0] in mnt:

        macro_name = words[0]

        actual_args = words[1].split(",")

        # Get MDT index
        mdt_index = mnt[macro_name]

        # Expand macro
        while mdt[mdt_index] != "MEND":

            expanded_line = mdt[mdt_index]

            expanded_line = expanded_line.replace("&ARG1", actual_args[0])
            expanded_line = expanded_line.replace("&ARG2", actual_args[1])

            print(expanded_line)

            mdt_index += 1

    else:

        if line not in ["MEND"]:
            print(line)

    i += 1


# ---------------- DISPLAY TABLES ----------------

print("\nMACRO NAME TABLE (MNT)")
for k, v in mnt.items():
    print(k, "->", v)

print("\nMACRO DEFINITION TABLE (MDT)")
for i, line in enumerate(mdt):
    print(i, line)