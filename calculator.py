# def sum(num1, operator, num2):
#     if operator == '+':
#         return num1 + num2
#     elif operator == '-':
#         return num1 - num2
#     elif operator == '*':
#         return num1 * num2
#     elif operator == '/':
#         return num1 / num2
#     else:
#         print{"invalid operator"}
        
#         num1 = int(input {"Enter a number: "})
#         operator = input {"enter a operator"
#         num2 = int(input ("Enter second number: "))
#         print(f"The calculation for {num1} and {num2} is {sum(num1, operator, num2)}")

# def calculate(num1, operator, num2):
#     if operator == '+':
#         return num1 + num2
#     elif operator == '-':
#         return num1 - num2
#     elif operator == '*':
#         return num1 * num2
#     elif operator == '/':
#             return num1 / num2
       
#     else:
#         print("There is an invalid operator")
        


# # Get user input
    
# num1 = int(input("Enter the first number: "))
# operator = input("Enter an operator (+, -, *, /): ")
# num2 = int(input("Enter the second number: "))

# # Display the result
# print(f"The result of {num1} {operator} {num2} is {calculate(num1, operator, num2)}")
# def calculate(num1, operator, num2):
#     if operator == '+':
#         return num1 + num2
#     elif operator == '-':
#         return num1 - num2
#     elif operator == '*':
#         return num1 * num2
#     elif operator == '/':
#         if num2 != 0:
#             return num1 / num2
#         else:
#             return "Error: Cannot divide by zero."
#     else:
#         return "Error: Invalid operator."


# try:
#     num1 = int(input("Enter the first number: "))
#     operator = input("Enter an operator (+, -, *, /): ")
#     num2 = int(input("Enter the second number: "))

#     result = calculate(num1, operator, num2)
#     print(f"The result of {num1} {operator} {num2} is {result}")

# except ValueError:
#     print("Error: Please enter numbers only.")
# def calculate(num1, operator, num2):
#     if operator == '+':
#         return num1 + num2
#     elif operator == '-':
#         return num1 - num2
#     elif operator == '*':
#         return num1 * num2
#     elif operator == '/':
#         if num2 != 0:
#             return num1 / num2
#         return "Cannot divide by zero."
#     else:
#         return "Invalid operator."


# # Collect all inputs first (as strings)
# num1 = input("Enter the first number: ")
# operator = input("Enter an operator (+, -, *, /): ")
# num2 = input("Enter the second number: ")

# # Now validate everything
# try:
#     num1 = float(num1)
#     num2 = float(num2)

#     result = calculate(num1, operator, num2)
#     print(f"The result is {result}")

# except ValueError:
#     print("Error: Numbers only! Please enter valid numbers.")

def is_number(value):
    try:
        float(value)
        return True
    except ValueError:
        return False


num1 = input("Enter first number: ")
operator = input("Enter operator (+, -, *, /): ")
num2 = input("Enter second number: ")

errors = []

if not is_number(num1):
    errors.append("First number must be a number.")

if not is_number(num2):
    errors.append("Second number must be a number.")

if operator not in ['+', '-', '*', '/']:
    errors.append("Operator must be +, -, * or /.")

if errors:
    print("\nErrors:")
    for error in errors:
        print("-", error)
else:
    num1 = float(num1)
    num2 = float(num2)
    print(f"Answer = {calculate(num1, operator, num2)}")