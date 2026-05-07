# Three Address Code Generator

expression = input("Enter Expression: ")

# Remove spaces
expression = expression.replace(" ", "")

operators = ['*', '/', '+', '-']

temp_count = 1

print("\nThree Address Code:\n")

# Convert expression into list
exp = list(expression)

while len(exp) > 3:

    for op in operators:

        while op in exp:

            index = exp.index(op)

            left = exp[index - 1]
            right = exp[index + 1]

            temp = "t" + str(temp_count)

            print(temp, "=", left, op, right)

            # Replace operation with temp variable
            exp[index - 1:index + 2] = [temp]

            temp_count += 1

# Final Assignment
print(exp[0], "=", exp[2])