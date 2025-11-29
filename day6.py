with open('day6_input.txt') as f:
    grid = [line.strip() for line in f.readlines()]

rows, cols = len(grid), len(grid[0])
start_r = start_c = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == '^':
            start_r, start_c = r, c
            break

directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def simulate(grid, start_r, start_c, obstacle_r=None, obstacle_c=None):
    r, c = start_r, start_c
    d = 0
    visited = set()
    states = set()
    
    while True:
        state = (r, c, d)
        if state in states:
            return "loop", visited
        states.add(state)
        
        visited.add((r, c))
        
        dr, dc = directions[d]
        nr, nc = r + dr, c + dc
        
        if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])):
            return "exit", visited
        
        if grid[nr][nc] == '#' or (nr == obstacle_r and nc == obstacle_c):
            d = (d + 1) % 4
        else:
            r, c = nr, nc

result, visited = simulate(grid, start_r, start_c)
part1 = len(visited)
print(part1)

part2 = 0
for obs_r, obs_c in visited:
    if (obs_r, obs_c) == (start_r, start_c):
        continue
    
    result, _ = simulate(grid, start_r, start_c, obs_r, obs_c)
    if result == "loop":
        part2 += 1

print(part2)
