def is_leap_year(year):
    if not isinstance(year, int):
        return "Year must be an integer"
    if year <= 0:
        return "Year must be positive"

    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return True
    else:
        return False

print(is_leap_year(2024))
