def bin_to_dec(binary):
    decimal = 0
    power = 0

    while binary > 0:
        bit = binary % 10
        decimal += bit * (2 ** power)
        power += 1
        binary //= 10
    return decimal

num = int(input("Enter binary number: "))
print("Decimal: ", bin_to_dec(num))