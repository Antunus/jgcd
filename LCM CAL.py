def gcd(a, b):
    """Find the Greatest Common Divisor using Euclidean algorithm"""
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    """Find the Least Common Multiple using the formula: LCM = (a * b) / GCD"""
    return abs(a * b) // gcd(a, b)

# Get input from user
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Calculate and display the LCM
result = lcm(num1, num2)
print(f"The LCM of {num1} and {num2} is: {result}")