import random

def calculate_conflicts(state):
    conflicts = 0
    n = len(state)

    for i in range(n):
        for j in range(i + 1, n):
            if state[i] == state[j]:
                conflicts += 1
            elif abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts

def generate_random_state(n):
    return [random.randint(0, n - 1) for _ in range(n)]

def get_best_neighbor(state):
    n = len(state)
    best_state = state[:]
    best_conflicts = calculate_conflicts(state)

    for col in range(n):
        original_row = state[col]

        for row in range(n):
            if row != original_row:
                new_state = state[:]
                new_state[col] = row
                conflicts = calculate_conflicts(new_state)

                if conflicts < best_conflicts:
                    best_state = new_state
                    best_conflicts = conflicts

    return best_state, best_conflicts

def hill_climbing(n, max_restarts):
    restart_count = 0

    while restart_count < max_restarts:
        current_state = generate_random_state(n)

        while True:
            current_conflicts = calculate_conflicts(current_state)

            if current_conflicts == 0:
                return current_state

            next_state, next_conflicts = get_best_neighbor(current_state)

            if next_conflicts >= current_conflicts:
                break

            current_state = next_state

        restart_count += 1

    return None

def print_board(state):
    n = len(state)
    print("\nChess Board:\n")
    for row in range(n):
        for col in range(n):
            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()

if __name__ == "__main__":
    n = int(input("Enter number of queens (n): "))
    max_restarts = int(input("Enter maximum number of restarts: "))
    solution = hill_climbing(n, max_restarts)
    if solution:
        print("\nSolution Found!")
        print("State Representation:", solution)
        print_board(solution)
    else:
        print("\nNo solution found within restart limit.")
