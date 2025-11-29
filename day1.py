with open('day1_input.txt') as f:
    lines = f.read().strip().split('\n')

left, right = [], []
for line in lines:
    l, r = map(int, line.split())
    left.append(l)
    right.append(r)

left.sort()
right.sort()

part1 = sum(abs(l - r) for l, r in zip(left, right))
print(part1)

from collections import Counter
right_count = Counter(right)
part2 = sum(x * right_count[x] for x in left)
print(part2)
