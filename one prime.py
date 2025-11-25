import math

# Read input
X = int(input())

# Function to check if a number is prime
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    # Check for factors up to sqrt(n)
    for i in range(3, int(math.isqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

# Print result
if is_prime(X):
    print("YES")
else:
    print("NO")
