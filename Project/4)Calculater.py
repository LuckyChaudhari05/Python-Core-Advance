num1 = float(input("Enter the first number: \n"))
num2 = float(input("Enter the second number: \n"))

def add(num1 ,num2):
    return num1 + num2

def sub(num1 ,num2):
    return num1 - num2

def mul(num1, num2):
    return num1 * num2

def div(num1, num2):
    if num2 == 0:
        return "Error: Division by zero is not allowed."
    return num1 / num2

def mod(num1, num2):
    if num2 == 0:
        return "Error: Modulus by zero is not allowed."
    return num1 % num2

def exp(num1, num2):
    return num1 ** num2


print("\n----- RESULTS -----")
print("Addition:", add(num1, num2))
print("Subtraction:", sub(num1, num2))
print("Multiplication:", mul(num1, num2))
print("Division:", div(num1, num2))
print("Modulus:", mod(num1, num2))
print("Exponentiation:", exp(num1, num2))