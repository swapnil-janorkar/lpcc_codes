import math

# Variable table
variables = {}

print("Arithmetic Expression Evaluator")
print("Type 'exit' to stop\n")

while True:

    expr = input("Enter Expression: ")

    if expr == "exit":
        break

    try:
        # Variable Assignment
        if "=" in expr:

            var, value = expr.split("=")

            var = var.strip()

            result = eval(value, {"__builtins__": None}, {
                "sqrt": math.sqrt,
                "sin": math.sin,
                "cos": math.cos,
                **variables
            })

            variables[var] = result

            print(var, "=", result)

        else:

            # Evaluate expression
            result = eval(expr, {"__builtins__": None}, {
                "sqrt": math.sqrt,
                "sin": math.sin,
                "cos": math.cos,
                **variables
            })

            print("Result =", result)

    except Exception as e:
        print("Error:", e)