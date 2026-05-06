import random

def calculate_conflicts(state):
    """
    Calculate number of attacking queen pairs.
    Lower is better. Goal is 0.
    """
    conflicts = 0
    n = len(state)

    for i in range(n):
        for j in range(i + 1, n):
            # Same row
            if state[i] == state[j]:
                conflicts += 1
            # Same diagonal
            if abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts

def random_state(n):
    """
    Generate random board configuration.
    state[i] = row position of queen in column i
    """
    return [random.randint(0, n - 1) for _ in range(n)]

def best_neighbor(state):
    """
    Generate all neighbors and return the best one
    """
    n = len(state)
    current_conflicts = calculate_conflicts(state)
    best_state = state[:]
    best_conflicts = current_conflicts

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


# -----------------------------
# Hill Climbing Algorithm
# -----------------------------
def hill_climbing(n, max_restarts=100):
    """
    Hill climbing with random restart
    """
    for restart in range(max_restarts):
        current_state = random_state(n)

        while True:
            current_conflicts = calculate_conflicts(current_state)

            if current_conflicts == 0:
                print(f"Solution found after {restart} restarts!")
                return current_state

            next_state, next_conflicts = best_neighbor(current_state)

            # If no better neighbor, break (local maxima)
            if next_conflicts >= current_conflicts:
                break

            current_state = next_state

    return None


# -----------------------------
# Print Board
# -----------------------------
def print_board(state):
    n = len(state)
    for row in range(n):
        for col in range(n):
            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


# -----------------------------
# Main
# -----------------------------
if __name__ == "__main__":
    n = 8
    solution = hill_climbing(n)

    if solution:
        print("Solution:", solution)
        print_board(solution)
    else:
        print("No solution found.")
