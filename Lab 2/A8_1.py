def dec_to_bin(n):
    binary = ""
    while n > 0:
        binary = str(n % 2) + binary
        n //= 2

    return binary
    
num = int(input("Enter decimal number: "))
print("Binary:", dec_to_bin(num))
