# 1. Sum and average of 5 numbers
def sum_and_average():
    numbers = []
    for i in range(5):
        num = float(input(f"Enter number {i+1}: "))
        numbers.append(num)
    total = sum(numbers)
    average = total / 5
    print(f"Sum: {total}")
    print(f"Average: {average}\n")

# Main menu
if __name__ == "__main__":
    while True:
        print("1. Sum & Average of 5 numbers")

        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            sum_and_average()
        elif choice == '2':
            square_and_cube()
        elif choice == '3':
            product()
        elif choice == '4':
            second_largest()
        elif choice == '5':
            vowel_or_consonant()
        elif choice == '6':
            break
        else:
            print("Invalid choice!\n")