from collections import deque

with open('day18_input.txt') as f:
    coords = [tuple(map(int, line.strip().split(','))) for line in f.readlines()]

size = 71
grid_size = 1024

def bfs(blocked):
    blocked_set = set(blocked)
    queue = deque([(0, 0, 0)])
    visited = {(0, 0)}
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while queue:
        x, y, dist = queue.popleft()
        
        if x == size - 1 and y == size - 1:
            return dist
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < size and 0 <= ny < size and (nx, ny) not in visited and (nx, ny) not in blocked_set:
                visited.add((nx, ny))
                queue.append((nx, ny, dist + 1))
    
    return -1

part1 = bfs(coords[:grid_size])
print(part1)

left, right = 0, len(coords)
result = None

while left <= right:
    mid = (left + right) // 2
    if bfs(coords[:mid]) == -1:
        result = mid
        right = mid - 1
    else:
        left = mid + 1

if result:
    print(f"{coords[result - 1][0]},{coords[result - 1][1]}")
