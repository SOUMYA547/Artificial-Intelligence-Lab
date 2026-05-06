n = int(input("Enter a number: "))

rev = 0
num = n

while num > 0:
    d = num % 10
    rev = rev * 10 + d
    num //= 10


print("Reverse of", n, "is:", rev)