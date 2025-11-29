import re

with open('day3_input.txt') as f:
    memory = f.read()

mul_pattern = r'mul\((\d{1,3}),(\d{1,3})\)'

part1 = sum(int(x) * int(y) for x, y in re.findall(mul_pattern, memory))
print(part1)

do_pattern = r"do\(\)|don't\(\)|mul\((\d{1,3}),(\d{1,3})\)"
enabled = True
part2 = 0

for match in re.finditer(do_pattern, memory):
    if match.group() == "do()":
        enabled = True
    elif match.group() == "don't()":
        enabled = False
    elif enabled and match.group(1):
        part2 += int(match.group(1)) * int(match.group(2))

print(part2)
