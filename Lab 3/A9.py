my_list = [
    (1, 2, 3),            # first element tuple
    ("a", "b", "c"),      # second element tuple
    (True, False)         # third element tuple
]

print("Initial my_list:", my_list)

my_list.append((1, 'a', True))

my_list.append(["sparta", 123])

print("Updated my_list:", my_list)
