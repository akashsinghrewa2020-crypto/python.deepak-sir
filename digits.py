# Read number of test cases
T = int(input())

# Process each test case
for _ in range(T):
    N = input().strip()  # Read the number as a string
    # Reverse the string and print digits separated by space
    print(" ".join(reversed(N)))
