with open('day9_input.txt') as f:
    disk_map = f.read().strip()

disk = []
file_id = 0
for i, digit in enumerate(disk_map):
    length = int(digit)
    if i % 2 == 0:
        disk.extend([file_id] * length)
        file_id += 1
    else:
        disk.extend([-1] * length)

left = 0
right = len(disk) - 1

while left < right:
    if disk[left] != -1:
        left += 1
    elif disk[right] == -1:
        right -= 1
    else:
        disk[left], disk[right] = disk[right], disk[left]
        left += 1
        right -= 1

part1 = sum(i * disk[i] for i in range(len(disk)) if disk[i] != -1)
print(part1)

disk = []
file_id = 0
files = []
for i, digit in enumerate(disk_map):
    length = int(digit)
    if i % 2 == 0:
        files.append((file_id, len(disk), length))
        disk.extend([file_id] * length)
        file_id += 1
    else:
        disk.extend([-1] * length)

for file_id, pos, size in reversed(files):
    free_pos = -1
    for i in range(len(disk)):
        if disk[i] == -1:
            consecutive = 0
            j = i
            while j < len(disk) and disk[j] == -1:
                consecutive += 1
                j += 1
            if consecutive >= size:
                free_pos = i
                break
        if i >= pos:
            break
    
    if free_pos != -1 and free_pos < pos:
        for i in range(size):
            disk[free_pos + i] = file_id
            disk[pos + i] = -1

part2 = sum(i * disk[i] for i in range(len(disk)) if disk[i] != -1)
print(part2)
