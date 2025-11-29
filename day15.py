with open('day15_input.txt') as f:
    parts = f.read().strip().split('\n\n')
    grid = [list(line) for line in parts[0].split('\n')]
    moves = parts[1].replace('\n', '')

rows, cols = len(grid), len(grid[0])

robot_r = robot_c = 0
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == '@':
            robot_r, robot_c = r, c
            grid[r][c] = '.'

direction_map = {'^': (-1, 0), 'v': (1, 0), '<': (0, -1), '>': (0, 1)}

def can_move(r, c, dr, dc):
    nr, nc = r + dr, c + dc
    if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] == '#':
        return False
    if grid[nr][nc] == '.':
        return True
    return can_move(nr, nc, dr, dc)

def move(r, c, dr, dc):
    nr, nc = r + dr, c + dc
    if grid[nr][nc] == '.':
        grid[nr][nc] = 'O'
        grid[r][c] = '.'
    else:
        move(nr, nc, dr, dc)
        grid[nr][nc] = 'O'
        grid[r][c] = '.'

for move_char in moves:
    dr, dc = direction_map[move_char]
    nr, nc = robot_r + dr, robot_c + dc
    
    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
        if grid[nr][nc] == 'O' and can_move(nr, nc, dr, dc):
            move(nr, nc, dr, dc)
        
        if grid[nr][nc] == '.':
            robot_r, robot_c = nr, nc

part1 = 0
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 'O':
            part1 += 100 * r + c

print(part1)
print(0)
