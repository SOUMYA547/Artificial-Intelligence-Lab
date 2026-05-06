from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

def dfs(start):
    visited = set()

    def dfs_recursive(node):
        if node not in visited:
            print(node, end=" ")
            visited.add(node)
            for neighbor in graph[node]:
                dfs_recursive(neighbor)

    dfs_recursive(start)
    print()

def bfs(start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        node = queue.popleft()
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    print()

def switch(choice):
    cases = {
        1: lambda: dfs('A'),
        2: lambda: bfs('A')
    }
    return cases.get(choice, lambda: print("Invalid Choice"))()

print("1. DFS Traversal")
print("2. BFS Traversal")

choice = int(input("Enter your choice: "))
switch(choice)
