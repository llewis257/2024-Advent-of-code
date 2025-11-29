with open('day4_input.txt') as f:
    grid = [line.strip() for line in f.readlines()]

rows, cols = len(grid), len(grid[0])
directions = [(0, 1), (1, 0), (1, 1), (1, -1), (0, -1), (-1, 0), (-1, -1), (-1, 1)]

def search_word(grid, r, c, dr, dc, word):
    for i, char in enumerate(word):
        nr, nc = r + i * dr, c + i * dc
        if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])) or grid[nr][nc] != char:
            return False
    return True

part1 = 0
for r in range(rows):
    for c in range(cols):
        for dr, dc in directions:
            if search_word(grid, r, c, dr, dc, "XMAS"):
                part1 += 1

print(part1)

part2 = 0
for r in range(1, rows - 1):
    for c in range(1, cols - 1):
        if grid[r][c] == 'A':
            tl = grid[r-1][c-1]
            tr = grid[r-1][c+1]
            bl = grid[r+1][c-1]
            br = grid[r+1][c+1]
            
            diag1 = tl + br
            diag2 = tr + bl
            
            if (diag1 in ["MS", "SM"]) and (diag2 in ["MS", "SM"]):
                part2 += 1

print(part2)
