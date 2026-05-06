def hex_to_oct(hex_value):
    decimal = int(hex_value, 16)

    octal = ""
    while decimal > 0:
        octal = str(decimal % 8) + octal
        decimal //= 8

    return octal

hex_val = input("Enter Hexadecimal value: ")
print("Octal:", hex_to_oct(hex_val))