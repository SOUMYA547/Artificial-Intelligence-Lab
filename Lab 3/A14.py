numbers = [10, 23, 4, 26, 4, 75, 24, 54]

i = 0
while i < len(numbers):
    if numbers[i] % 2 == 0:   # check even
        print(numbers[i])
    i += 1
