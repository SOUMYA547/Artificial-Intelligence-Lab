def factor(n):
    if n < 0:
        return "Factorial not defined for negative numbers"
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

# Example
print(factor(98))   # Output → 120
