A, B, C, D = map(int, input().split())

# We only need the last two digits, so use modulo to avoid overflow
result = (A % 100) * (B % 100) % 100
result = result * (C % 100) % 100
result = result * (D % 100) % 100

# Print result with no leading zeros unless the result is actually 0
print(result)
