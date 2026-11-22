# Program to perform arithmetic operations on two numbers

# Taking input from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Performing arithmetic operations
print("\nResults of Arithmetic Operations:")
print(f"Addition: {num1} + {num2} = {num1 + num2}")
print(f"Subtraction: {num1} - {num2} = {num1 - num2}")
print(f"Multiplication: {num1} * {num2} = {num1 * num2}")

# Handling division safely
if num2 != 0:
    print(f"Division: {num1} / {num2} = {num1 / num2}")
    print(f"Modulus: {num1} % {num2} = {num1 % num2}")
    print(f"Floor Division: {num1} // {num2} = {num1 // num2}")
else:
    print("Division, Modulus, and Floor Division cannot be performed (division by zero).")

# Exponentiation
print(f"Exponentiation: {num1} ** {num2} = {num1 ** num2}")
