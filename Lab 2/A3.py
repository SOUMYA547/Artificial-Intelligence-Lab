n = int(input("Enter a number: "))
num = n
sum_of_powers = 0

digits = len(str(n))
             
while num > 0:
    d = num % 10
    sum_of_powers += d ** digits
    num //= 10

if sum_of_powers == n:
    print(n, "is an Armstrong number.")
else:
    print(n, "is not a Armstrong number.")