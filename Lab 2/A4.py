print("Armstrong numbers between 1 and 100000000:")

for n in range(1, 10000):
    num = n
    digits = len(str(n))
    sum_of_powers = 0

    while num > 0:
        d = num % 10
        sum_of_powers += d ** digits
        num //= 10

    if sum_of_powers == n:
        print(n)