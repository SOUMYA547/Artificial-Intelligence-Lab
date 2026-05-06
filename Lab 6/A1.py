import heapq
import math
from collections import deque
import matplotlib.pyplot as plt

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def euclidean(a, b):
    return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

def a_star(grid, start, goal, heuristic, moves):
    rows, cols = len(grid), len(grid[0])
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_cost = {start: 0}

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1]

        for dx, dy in moves:
            nx, ny = current[0] + dx, current[1] + dy
            neighbor = (nx, ny)

            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                step_cost = math.sqrt(2) if abs(dx) == 1 and abs(dy) == 1 else 1
                new_cost = g_cost[current] + step_cost

                if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                    g_cost[neighbor] = new_cost
                    f_cost = new_cost + heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f_cost, neighbor))
                    came_from[neighbor] = current
    return None

def bfs(grid, start, goal, moves):
    queue = deque([start])
    came_from = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        for dx, dy in moves:
            nx, ny = current[0] + dx, current[1] + dy
            neighbor = (nx, ny)

            if (0 <= nx < len(grid) and 0 <= ny < len(grid[0])
                and grid[nx][ny] == 0 and neighbor not in came_from):
                came_from[neighbor] = current
                queue.append(neighbor)
    return None

def ucs(grid, start, goal, moves):
    pq = [(0, start)]
    came_from = {start: None}
    cost_so_far = {start: 0}

    while pq:
        cost, current = heapq.heappop(pq)

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        for dx, dy in moves:
            nx, ny = current[0] + dx, current[1] + dy
            neighbor = (nx, ny)

            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == 0:
                new_cost = cost + 1
                if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                    cost_so_far[neighbor] = new_cost
                    pq.append((new_cost, neighbor))
                    came_from[neighbor] = current
    return None

def visualize(grid, path, title):
    plt.figure()
    plt.imshow(grid, cmap="gray_r")

    if path:
        x = [p[1] for p in path]
        y = [p[0] for p in path]
        plt.plot(x, y, color="red", linewidth=2)

    plt.scatter(start[1], start[0], color="green", s=100, label="Start")
    plt.scatter(goal[1], goal[0], color="blue", s=100, label="Goal")
    plt.legend()
    plt.title(title)
    plt.grid(True)
    plt.show()

if __name__ == "__main__":

    grid = [
        [0, 0, 0, 0, 1],
        [1, 1, 0, 0, 1],
        [0, 0, 0, 1, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 0, 1, 0]
    ]

    start = (0, 0)
    goal = (4, 4)

    moves_4 = [(-1,0), (1,0), (0,-1), (0,1)]
    moves_8 = moves_4 + [(-1,-1), (-1,1), (1,-1), (1,1)]

    path_astar = a_star(grid, start, goal, manhattan, moves_4)
    path_bfs = bfs(grid, start, goal, moves_4)
    path_ucs = ucs(grid, start, goal, moves_4)

    visualize(grid, path_astar, "A* Search (Manhattan Heuristic)")
    visualize(grid, path_bfs, "Breadth First Search")
    visualize(grid, path_ucs, "Uniform Cost Search")
