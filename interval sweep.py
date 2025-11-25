a, b = map(int, input().split())

n = a + b

if n == 0:
    print("NO")
elif a == n // 2 or a == (n + 1) // 2:
    print("YES")
else:
    print("NO")
