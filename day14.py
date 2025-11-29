import re
from collections import Counter

with open('day14_input.txt') as f:
    lines = f.readlines()

robots = []
for line in lines:
    nums = list(map(int, re.findall(r'-?\d+', line)))
    robots.append((nums[0], nums[1], nums[2], nums[3]))

width, height = 101, 103

def simulate(steps):
    positions = []
    for px, py, vx, vy in robots:
        nx = (px + vx * steps) % width
        ny = (py + vy * steps) % height
        positions.append((nx, ny))
    return positions

positions = simulate(100)
quadrants = [0, 0, 0, 0]

for x, y in positions:
    if x < width // 2 and y < height // 2:
        quadrants[0] += 1
    elif x > width // 2 and y < height // 2:
        quadrants[1] += 1
    elif x < width // 2 and y > height // 2:
        quadrants[2] += 1
    elif x > width // 2 and y > height // 2:
        quadrants[3] += 1

part1 = 1
for q in quadrants:
    part1 *= q

print(part1)

for step in range(1, 10000):
    positions = simulate(step)
    counter = Counter(positions)
    
    if len(counter) == len(robots):
        print(step)
        break
