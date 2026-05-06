def Sum(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total

# Example:
print(Sum(10, 20, 30))    # Output → 60
