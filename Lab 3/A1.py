import math
from numbers import Number

def _to_number(x):
    """Try to convert x to a float if it's a numeric string; otherwise return x."""
    if isinstance(x, str):
        x = x.strip()
        try:
           
            return float(x)
        except ValueError:
            return x
    return x

def compare_values(a, b):

    a = _to_number(a)
    b = _to_number(b)

    
    if a is None or b is None:
        print("Error: one or both values are None.")
        return

    
    if not isinstance(a, Number) or not isinstance(b, Number):
        print(f"Error: non-numeric input detected (a={a!r}, b={b!r}).")
        return

    if math.isnan(a) or math.isnan(b):
        print("Error: one or both values are NaN (not a number).")
        return

    
    if math.isinf(a) or math.isinf(b):
        if math.isinf(a) and math.isinf(b):
            
            if a == b:
                print(f"Both are the same infinity: {a}.")
            else:
                print(f"One is +inf and the other is -inf. ({a}, {b})")
        else:
            bigger = 'a' if a > b else 'b'
            print(f"One value is infinite; {bigger} is greater ({a}, {b}).")
        return

    
    if math.isclose(a, b, rel_tol=1e-9, abs_tol=0.0):
        print(f"a and b are equal (a={a}, b={b}).")
        return

    
    if a > b:
        print(f"a is greater than b (a={a}, b={b}).")
    else:
        print(f"b is greater than a (a={a}, b={b}).")

a = 10
b = 20

compare_values(a, b)
