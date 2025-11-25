# Read input number as string
N = input().strip()

# Reverse the number and remove leading zeros
reversed_N = N[::-1].lstrip('0')

# Check if the original number is a palindrome
if N == N[::-1]:
    palindrome_result = "YES"
else:
    palindrome_result = "NO"

# Print results
print(reversed_N)
print(palindrome_result)
