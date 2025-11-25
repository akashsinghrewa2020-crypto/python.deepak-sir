# Read number of test cases
T = int(input())

for _ in range(T):
    X, Y = map(int, input().split())

    # Determine the range between X and Y (excluding both)
    start = min(X, Y) + 1
    end = max(X, Y)

    # Calculate sum of odd numbers
    total = sum(i for i in range(start, end) if i % 2 == 1)

    print(total)
