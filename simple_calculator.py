# SOLUTION: A Simple Calculator Program

# Ask the user for input

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("\nUse any of the arithmetic operators below to carry out your calculation: (+, -, *, /, //, **, %)\n")
# print("+, -, *, /, //, **, %")
operator = input("Enter the operator: ")
print("")


# Carry out the operation/calculation and print the result.

# Addition Operation
if operator == '+':
    result = num1 + num2
    # Print the result
    print(f"RESULT: {num1} {operator} {num2} = {result}")

elif operator == '-':
    result = num1 - num2
    # Print the result
    print(f"RESULT: {num1} {operator} {num2} = {result}")

elif operator == '*':
    result = num1 * num2
    # Print the result
    print(f"RESULT: {num1} {operator} {num2} = {result}")

elif operator == '**':
    result = num1 ** num2
    # Print the result
    print(f"RESULT: {num1} {operator} {num2} = {result}")

elif operator == '%':
    if num2 != 0:
        result = num1 % num2
        # Print the result
        print(f"RESULT: {num1} {operator} {num2} = {result}")
    
    else:
        print("Error: Modulus operation by zero is not possible.")

elif operator == '/':
    if num2 != 0:
        result = num1 / num2
        # Print the result
        print(f"RESULT: {num1} {operator} {num2} = {result}")
    
    else:
        print("Error: Division by zero is not possible.")

elif operator == '//':
    if num2 != 0:
        result = num1 // num2
        # Print the result
        print(f"RESULT: {num1} {operator} {num2} = {result}")
    
    else:
        print("Error: Integer division by zero is not possible.")

else:
    print("Invalid Operation. Please use only the listed operators: +, -, *, /, //, **, %")
    