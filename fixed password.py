correct_password = 1999

while True:
    try:
        X = int(input())  # Read a line and convert to integer
        if X == correct_password:
            print("Correct")
            break  # Terminate the program
        else:
            print("Wrong")
    except EOFError:
        break  # Stop if no more input
