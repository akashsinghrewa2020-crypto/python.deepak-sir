while True:
    # Read a line and split into two integers
    try:
        line = input()
        N, M = map(int, line.split())
    except EOFError:
        break  # Stop if no more input

    # Terminate if N or M is less than or equal to 0
    if N <= 0 or M <= 0:
        break

    # Determine the start and end of the range
    start = min(N, M)
    end = max(N, M)

    # Generate numbers and compute sum
    numbers = list(range(start, end + 1))
    total = sum(numbers)

    # Print the result
    print(" ".join(map(str, numbers)) + f" sum ={total}")
