n = input().strip()

# Check if the number contains a decimal point
if '.' in n:
    integer_part, decimal_part = n.split('.')
    
    # If decimal part is all zeros → it's actually an integer
    if int(decimal_part) == 0:
        print("int", int(integer_part))
    else:
        print("float", int(integer_part), f"0.{decimal_part}")
else:
    # Pure integer input
    print("int", int(n))
