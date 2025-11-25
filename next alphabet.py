c = input().strip()

# Compute next character (with wrap-around)
if c == 'z':
    print('a')
else:
    print(chr(ord(c) + 1))
