with open('day12_input.txt') as f:
    grid = [line.strip() for line in f.readlines()]

rows, cols = len(grid), len(grid[0])
visited = set()
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def get_region(r, c, plant):
    stack = [(r, c)]
    region = set()
    
    while stack:
        r, c = stack.pop()
        if (r, c) in region or (r, c) in visited:
            continue
        if not (0 <= r < rows and 0 <= c < cols) or grid[r][c] != plant:
            continue
        
        region.add((r, c))
        visited.add((r, c))
        
        for dr, dc in directions:
            stack.append((r + dr, c + dc))
    
    return region

def count_perimeter(region):
    perimeter = 0
    for r, c in region:
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (nr, nc) not in region:
                perimeter += 1
    return perimeter

def count_sides(region):
    sides = 0
    for r, c in region:
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (nr, nc) not in region:
                if dr == 0:
                    if (r - 1, c) not in region or (r - 1, nc) in region:
                        sides += 1
                else:
                    if (r, c - 1) not in region or (nr, c - 1) in region:
                        sides += 1
    return sides

part1 = 0
part2 = 0

for r in range(rows):
    for c in range(cols):
        if (r, c) not in visited:
            plant = grid[r][c]
            region = get_region(r, c, plant)
            area = len(region)
            perimeter = count_perimeter(region)
            sides = count_sides(region)
            
            part1 += area * perimeter
            part2 += area * sides

print(part1)
print(part2)
