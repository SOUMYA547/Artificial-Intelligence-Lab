# Graph Coloring using Backtracking

# Adjacency List Representation
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D', 'E'],
    'D': ['B', 'C', 'E', 'F'],
    'E': ['C', 'D', 'F', 'G'],
    'F': ['D', 'E', 'G'],
    'G': ['E', 'F']
}

vertices = list(graph.keys())
n = len(vertices)

# Function to check if assigning color is safe
def is_safe(vertex, color, color_map):
    for neighbor in graph[vertex]:
        if neighbor in color_map and color_map[neighbor] == color:
            return False
    return True

# Backtracking function
def backtrack(index, m, color_map):
    if index == n:
        return True
    
    vertex = vertices[index]
    
    for color in range(1, m + 1):
        if is_safe(vertex, color, color_map):
            color_map[vertex] = color
            
            if backtrack(index + 1, m, color_map):
                return True
            
            # Backtrack
            del color_map[vertex]
    
    return False

# Function to find minimum colors (Chromatic Number)
def find_chromatic_number():
    for m in range(1, n + 1):
        color_map = {}
        if backtrack(0, m, color_map):
            print(f"Coloring Possible with {m} colors")
            for vertex in vertices:
                print(f"Vertex {vertex} → Color {color_map[vertex]}")
            print(f"\nMinimum number of colors required = {m}")
            return

find_chromatic_number()