from collections import defaultdict

with open('day11_input.txt') as f:
    stones = list(map(int, f.read().strip().split()))

def blink(stone_counts, blinks):
    for _ in range(blinks):
        new_counts = defaultdict(int)
        for stone, count in stone_counts.items():
            if stone == 0:
                new_counts[1] += count
            elif len(str(stone)) % 2 == 0:
                s = str(stone)
                left = int(s[:len(s)//2])
                right = int(s[len(s)//2:])
                new_counts[left] += count
                new_counts[right] += count
            else:
                new_counts[stone * 2024] += count
        stone_counts = new_counts
    return stone_counts

stone_counts = defaultdict(int)
for stone in stones:
    stone_counts[stone] += 1

counts_25 = blink(stone_counts.copy(), 25)
part1 = sum(counts_25.values())
print(part1)

counts_75 = blink(stone_counts.copy(), 75)
part2 = sum(counts_75.values())
print(part2)
