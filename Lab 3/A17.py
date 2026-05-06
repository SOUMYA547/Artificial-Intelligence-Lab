import math

try:
    result = math.exp(500)
    print(result)
except OverflowError as e:
    print("OverflowError:", e)
