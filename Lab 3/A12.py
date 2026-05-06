def is_prime(n):
    """Check if a number is prime."""
    if not isinstance(n, int):
        return False
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # check odd divisors
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


# --- Take user array input ---
size = int(input("Enter how many numbers you want to input: "))

arr = []
for i in range(size):
    value = input(f"Enter element {i+1}: ")
    try:
        value = int(value)         # convert to integer
        arr.append(value)
    except ValueError:
        print("Invalid input, skipping this value.")

# --- Find prime numbers ---
prime_numbers = []

for num in arr:
    if is_prime(num):
        prime_numbers.append(num)

# --- Print result ---
print("Prime numbers in the array:", prime_numbers)
