import math

def to_number(x):
    """Safely convert input to a float if possible, otherwise return None."""
    x = x.strip()
    try:
        return float(x)
    except ValueError:
        return None

# --- Take user inputs ---
a_input = input("Enter the first number: ")
b_input = input("Enter the second number: ")
c_input = input("Enter the third number: ")

a = to_number(a_input)
b = to_number(b_input)
c = to_number(c_input)

if a is None or b is None or c is None:
    print("Error: All inputs must be valid numbers.")
elif math.isnan(a) or math.isnan(b) or math.isnan(c):
    print("Error: Inputs cannot be NaN (Not a Number).")
else:

    if math.isinf(a) or math.isinf(b) or math.isinf(c):
        greatest = None
        if a > b and a > c:
            greatest = a
        elif b > a and b > c:
            greatest = b
        else:
            greatest = c
        print(f"The greatest number is: {greatest}")
    else:
       
        if a >= b and a >= c:
            print(f"The greatest number is: {a}")
        elif b >= a and b >= c:
            print(f"The greatest number is: {b}")
        else:
            print(f"The greatest number is: {c}")
