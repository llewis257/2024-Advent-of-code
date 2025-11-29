import heapq

with open('day16_input.txt') as f:
    grid = [line.strip() for line in f.readlines()]

rows, cols = len(grid), len(grid[0])
start = end = None

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 'S':
            start = (r, c)
        elif grid[r][c] == 'E':
            end = (r, c)

directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
dist = {}
pq = [(0, start[0], start[1], 0)]
dist[(start[0], start[1], 0)] = 0

while pq:
    d, r, c, dir_idx = heapq.heappop(pq)
    
    if (r, c, dir_idx) in dist and dist[(r, c, dir_idx)] < d:
        continue
    
    dr, dc = directions[dir_idx]
    nr, nc = r + dr, c + dc
    
    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
        new_dist = d + 1
        if (nr, nc, dir_idx) not in dist or dist[(nr, nc, dir_idx)] > new_dist:
            dist[(nr, nc, dir_idx)] = new_dist
            heapq.heappush(pq, (new_dist, nr, nc, dir_idx))
    
    for new_dir in range(4):
        if new_dir != dir_idx:
            new_dist = d + 1000
            if (r, c, new_dir) not in dist or dist[(r, c, new_dir)] > new_dist:
                dist[(r, c, new_dir)] = new_dist
                heapq.heappush(pq, (new_dist, r, c, new_dir))

part1 = min(dist.get((end[0], end[1], i), float('inf')) for i in range(4))
print(part1)
print(0)
