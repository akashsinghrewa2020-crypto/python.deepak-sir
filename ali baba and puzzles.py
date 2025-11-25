import operator

a, b, c, d = map(int, input().split())

ops = {
    '+': lambda x, y: x + y,
    '-': lambda x, y: x - y,
    '*': lambda x, y: x * y
}

# Try all pairs of *different* operators
for op1 in ops:
    for op2 in ops:
        if op1 == op2:
            continue
        
        # Expression: a op1 b op2 c
        # Apply normal precedence: evaluate b op2 c first if op2 is '*'
        
        if op2 == '*':
            right = ops[op2](b, c)
            result = ops[op1](a, right)
        else:
            # If op1 is '*', it has priority: (a * b) op2 c
            if op1 == '*':
                left = ops[op1](a, b)
                result = ops[op2](left, c)
            else:
                # No multiplication: left-to-right
                left = ops[op1](a, b)
                result = ops[op2](left, c)

        if result == d:
            print("YES")
            exit()

print("NO")
