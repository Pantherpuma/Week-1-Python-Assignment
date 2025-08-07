
# Basic Calculator Program

# Ask the user to input the first number
num1 = float(input("30: "))

# Ask the user to input the second number
num2 = float(input("17: "))

# Ask the user to input the operation
operation = input("+, -, *, /): ")

# Perform the operation and display the result
if operation == '+':
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == '-':
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == '*':
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Cannot divide by zero.")
else:
    print("Invalid operation entered. Please use +, -, *, or /.")
