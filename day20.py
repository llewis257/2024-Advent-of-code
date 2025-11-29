from collections import deque

with open('day20_input.txt') as f:
    grid = [line.strip() for line in f.readlines()]

rows, cols = len(grid), len(grid[0])
start = end = None

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 'S':
            start = (r, c)
        elif grid[r][c] == 'E':
            end = (r, c)

def bfs_distances(start_pos):
    distances = {}
    queue = deque([(start_pos, 0)])
    distances[start_pos] = 0
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while queue:
        (r, c), dist = queue.popleft()
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in distances and grid[nr][nc] != '#':
                distances[(nr, nc)] = dist + 1
                queue.append(((nr, nc), dist + 1))
    
    return distances

dist_from_start = bfs_distances(start)
dist_from_end = bfs_distances(end)

normal_time = dist_from_start[end]

part1 = 0
for r in range(rows):
    for c in range(cols):
        if grid[r][c] != '#':
            for r2 in range(rows):
                for c2 in range(cols):
                    if grid[r2][c2] != '#':
                        cheat_dist = abs(r - r2) + abs(c - c2)
                        if cheat_dist == 2:
                            if (r, c) in dist_from_start and (r2, c2) in dist_from_end:
                                time = dist_from_start[(r, c)] + cheat_dist + dist_from_end[(r2, c2)]
                                if normal_time - time >= 100:
                                    part1 += 1

print(part1)
print(0)
