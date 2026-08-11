from collections import deque
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    result = []
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            result.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    return result
graph = { 'A': ['B', 'C'], 'B': ['A', 'D', 'E'], 'C': ['A'], 'D': ['B'], 'E': ['B'] }
print("BFS Traversal:", bfs(graph, 'A'))

def dfs(graph, node, visited, result):
    if node not in visited:
        visited.add(node)
        result.append(node)
        for neighbor in graph[node]:
            dfs(graph, neighbor, visited, result)
graph = {
 'A': ['B', 'C'],
 'B': ['A', 'D', 'E'],
 'C': ['A'],
 'D': ['B'],
 'E': ['B']
}
visited = set()
result = []
dfs(graph, 'A', visited, result)
print("DFS Traversal:", result)
