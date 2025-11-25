N = input().strip()

a = int(N[0])
b = int(N[1])

if b != 0 and a % b == 0:
    print("YES")
elif a != 0 and b % a == 0:
    print("YES")
else:
    print("NO")
