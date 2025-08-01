num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
operation = input("Enter the operation (+, -, *, /): ")
num1 = float(num1)
num2 = float(num2)
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
      result = "Error: Devision by zero"
else:
 result = "Invalid operation"
 print("Result:", result)
print(f"{num1} {operation} {num2} = {result}")

