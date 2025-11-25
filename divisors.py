# Read input
N = int(input())

# Loop through all numbers from 1 to N
for i in range(1, N + 1):
    if N % i == 0:  # Check if i divides N exactly
        print(i)
