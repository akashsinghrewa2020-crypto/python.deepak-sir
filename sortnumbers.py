a, b, c = map(int, input().split())

nums = [a, b, c]
sorted_nums = sorted(nums)

# Print sorted numbers
for x in sorted_nums:
    print(x)

print()  # blank line

# Print original order
for x in nums:
    print(x)
