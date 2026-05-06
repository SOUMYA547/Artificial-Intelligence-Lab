import heapq

GOAL_STATE = ((1, 2, 3),
              (4, 5, 6),
              (7, 8, 0))

MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]


class PuzzleState:
    def __init__(self, state, parent=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.g = g 
        self.h = h  
        self.f = g + h

    def __lt__(self, other):
        return self.f < other.f


def h1_misplaced_tiles(state):
    count = 0
    for i in range(3):
        for j in range(3):
            if state[i][j] != 0 and state[i][j] != GOAL_STATE[i][j]:
                count += 1
    return count

def h2_manhattan_distance(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            value = state[i][j]
            if value != 0:
                goal_x = (value - 1) // 3
                goal_y = (value - 1) % 3
                distance += abs(i - goal_x) + abs(j - goal_y)
    return distance

def get_neighbors(state):
    neighbors = []
    x = y = 0

    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                x, y = i, j

    for dx, dy in MOVES:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [list(row) for row in state]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            neighbors.append(tuple(tuple(row) for row in new_state))

    return neighbors

def a_star(start_state, heuristic):
    open_list = []
    closed_set = set()

    h = heuristic(start_state)
    start_node = PuzzleState(start_state, None, 0, h)
    heapq.heappush(open_list, start_node)

    nodes_explored = 0

    while open_list:
        current = heapq.heappop(open_list)
        nodes_explored += 1

        if current.state == GOAL_STATE:
            return current, nodes_explored

        closed_set.add(current.state)

        for neighbor in get_neighbors(current.state):
            if neighbor in closed_set:
                continue

            g = current.g + 1
            h = heuristic(neighbor)
            neighbor_node = PuzzleState(neighbor, current, g, h)
            heapq.heappush(open_list, neighbor_node)

    return None, nodes_explored

def print_solution(node):
    path = []
    while node:
        path.append(node.state)
        node = node.parent
    path.reverse()

    for step in path:
        for row in step:
            print(row)
        print("-----")

    print("Solution Depth:", len(path) - 1)

if __name__ == "__main__":
    start_state = ((1, 2, 3),
                   (4, 0, 6),
                   (7, 5, 8))

    print("🔹 Using H1: Misplaced Tiles")
    solution1, nodes1 = a_star(start_state, h1_misplaced_tiles)
    print_solution(solution1)
    print("Nodes Explored:", nodes1)

    print("\n🔹 Using H2: Manhattan Distance")
    solution2, nodes2 = a_star(start_state, h2_manhattan_distance)
    print_solution(solution2)
    print("Nodes Explored:", nodes2)
