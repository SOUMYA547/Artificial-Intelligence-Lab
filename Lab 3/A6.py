def common_members(arr1, arr2):
    common = [x for x in arr1 if x in arr2]
    print("Common elements:", common)

common_members([1, 2, 3, 4], [2, 4, 6, 8])
