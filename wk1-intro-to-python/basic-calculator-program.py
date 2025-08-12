first_number = int(input("Enter the first number: "))
second_number = int(input("Enter the second number: "))
math_operator = input("Enter the mathematical operator (+, -, *, /): ")

if math_operator == '+':
    result = first_number + second_number
elif math_operator == '-':
    result = first_number - second_number
elif math_operator == '*':
    result = first_number * second_number
elif math_operator == '/':
    if second_number != 0:
        result = first_number / second_number
    else:
        result = "Error: Division by zero is not allowed."

print(f"{first_number} {math_operator} {second_number} = {result}")