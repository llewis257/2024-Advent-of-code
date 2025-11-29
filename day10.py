with open('day10_input.txt') as f:
    grid = [line.strip() for line in f.readlines()]

rows, cols = len(grid), len(grid[0])
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def dfs_score(r, c, visited):
    if grid[r][c] == '9':
        return 1
    
    current_height = int(grid[r][c])
    score = 0
    
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
            next_height = int(grid[nr][nc])
            if next_height == current_height + 1:
                visited.add((nr, nc))
                score += dfs_score(nr, nc, visited)
                visited.remove((nr, nc))
    
    return score

def dfs_rating(r, c):
    if grid[r][c] == '9':
        return 1
    
    current_height = int(grid[r][c])
    rating = 0
    
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            next_height = int(grid[nr][nc])
            if next_height == current_height + 1:
                rating += dfs_rating(nr, nc)
    
    return rating

part1 = 0
part2 = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == '0':
            visited = {(r, c)}
            part1 += dfs_score(r, c, visited)
            part2 += dfs_rating(r, c)

print(part1)
print(part2)
