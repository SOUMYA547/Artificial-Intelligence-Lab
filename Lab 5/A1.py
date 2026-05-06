from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A'],
    'D': ['B'],
    'E': ['B']
}

def dfs(start):
    visited = []
    stack = [start]

    while stack:
        node = stack.pop()
        if node not in visited:
            print(node, end=" ")
            visited.append(node)

            # Add neighbors in reverse order
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)
    print()

def bfs(start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()
        if node not in visited:
            print(node, end=" ")
            visited.append(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    print()

while True:
    print("\n--- MENU ---")
    print("1. DFS")
    print("2. BFS")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        start = input("Enter starting node: ")
        print("DFS Traversal:")
        dfs(start)

    elif choice == 2:
        start = input("Enter starting node: ")
        print("BFS Traversal:")
        bfs(start)

    elif choice == 3:
        print("Exiting program")
        break

    else:
        print("Invalid choice")
