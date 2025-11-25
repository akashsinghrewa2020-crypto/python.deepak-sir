n, m, k = map(int, input().split())

# Use C-type: 1 eye, 1 mouth, 1 body
xC = min(n, m, k)
n -= xC
m -= xC
k -= xC

# Use A-type: 2 eyes, 1 body
xA = min(n // 2, k)

print(xC + xA)
