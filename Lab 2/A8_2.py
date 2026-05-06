def dec_to_hex(n):
    hex_digits = "0123456789ABCDEF"
    hexa = ""
    while n > 0:
        hexa = hex_digits[n % 16] + hexa
        n //= 16

    return hexa

num = int(input("Enter decimal number:"))
print("Hexadecimal:", dec_to_hex(num))