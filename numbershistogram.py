# Read input
S = input()            # Symbol
N = int(input())       # Number of numbers
numbers = list(map(int, input().split()))  # List of numbers

# For each number, print the symbol repeated that many times
for x in numbers:
    print(S * x)
