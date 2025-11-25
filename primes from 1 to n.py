# Read input
N = int(input())

# Function to check if a number is prime
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

# Print all prime numbers from 2 to N
for i in range(2, N + 1):
    if is_prime(i):
        print(i, end=" ")
