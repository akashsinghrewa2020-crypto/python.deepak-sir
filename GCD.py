# Read input
A, B = map(int, input().split())

# Function to compute GCD using Euclidean algorithm
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Print the GCD
print(gcd(A, B))
