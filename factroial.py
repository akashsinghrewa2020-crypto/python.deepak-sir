# Function to calculate factorial of a number
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Read number of test cases
T = int(input())

# Process each test case
for _ in range(T):
    N = int(input())
    print(factorial(N))
