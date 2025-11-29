from collections import defaultdict
from math import gcd

with open('day8_input.txt') as f:
    grid = [line.strip() for line in f.readlines()]

rows, cols = len(grid), len(grid[0])
antennas = defaultdict(list)

for r in range(rows):
    for c in range(cols):
        if grid[r][c] != '.':
            antennas[grid[r][c]].append((r, c))

antinodes_part1 = set()
antinodes_part2 = set()

for freq, positions in antennas.items():
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            r1, c1 = positions[i]
            r2, c2 = positions[j]
            
            dr = r2 - r1
            dc = c2 - c1
            
            antinode1 = (r1 - dr, c1 - dc)
            antinode2 = (r2 + dr, c2 + dc)
            
            if 0 <= antinode1[0] < rows and 0 <= antinode1[1] < cols:
                antinodes_part1.add(antinode1)
            if 0 <= antinode2[0] < rows and 0 <= antinode2[1] < cols:
                antinodes_part1.add(antinode2)
            
            g = gcd(abs(dr), abs(dc))
            step_r = dr // g
            step_c = dc // g
            
            for k in range(-max(rows, cols), max(rows, cols)):
                r = r1 + k * step_r
                c = c1 + k * step_c
                if 0 <= r < rows and 0 <= c < cols:
                    antinodes_part2.add((r, c))

print(len(antinodes_part1))
print(len(antinodes_part2))
