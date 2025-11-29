import re

with open('day13_input.txt') as f:
    content = f.read().strip()

machines = []
for block in content.split('\n\n'):
    lines = block.split('\n')
    ax, ay = map(int, re.findall(r'\d+', lines[0]))
    bx, by = map(int, re.findall(r'\d+', lines[1]))
    px, py = map(int, re.findall(r'\d+', lines[2]))
    machines.append(((ax, ay), (bx, by), (px, py)))

def solve(ax, ay, bx, by, px, py):
    det = ax * by - ay * bx
    if det == 0:
        return 0
    
    a = (px * by - py * bx) / det
    b = (ax * px - ay * py) / det
    
    if a >= 0 and b >= 0 and a == int(a) and b == int(b):
        return int(a) * 3 + int(b)
    return 0

part1 = 0
for (ax, ay), (bx, by), (px, py) in machines:
    part1 += solve(ax, ay, bx, by, px, py)

print(part1)

part2 = 0
offset = 10000000000000
for (ax, ay), (bx, by), (px, py) in machines:
    part2 += solve(ax, ay, bx, by, px + offset, py + offset)

print(part2)
