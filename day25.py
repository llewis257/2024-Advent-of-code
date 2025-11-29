with open('day25_input.txt') as f:
    blocks = f.read().strip().split('\n\n')

locks = []
keys = []

for block in blocks:
    lines = block.split('\n')
    heights = [0] * 5
    
    for line in lines[1:-1]:
        for i, char in enumerate(line):
            if char == '#':
                heights[i] += 1
    
    if lines[0] == '#####':
        locks.append(heights)
    else:
        keys.append(heights)

part1 = 0
for lock in locks:
    for key in keys:
        fits = True
        for i in range(5):
            if lock[i] + key[i] > 5:
                fits = False
                break
        if fits:
            part1 += 1

print(part1)
print(0)
