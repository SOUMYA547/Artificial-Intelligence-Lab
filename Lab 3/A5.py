def extract_even(numbers):
    even_list = [x for x in numbers if isinstance(x, (int, float)) and x % 2 == 0]
    return even_list

# Example
print(extract_even([1, 2, 3, 4, 5, 6, 8,9, 1, 17, 8, 6, 4, 12, 14, 11, 14, 13, 17]))
