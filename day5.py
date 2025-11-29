with open('day5_input.txt') as f:
    content = f.read().strip().split('\n\n')

rules_lines = content[0].split('\n')
updates_lines = content[1].split('\n')

rules = {}
for line in rules_lines:
    x, y = map(int, line.split('|'))
    if x not in rules:
        rules[x] = set()
    rules[x].add(y)

def is_ordered(update):
    for i in range(len(update)):
        for j in range(i + 1, len(update)):
            if update[i] in rules and update[j] in rules[update[i]]:
                continue
            elif update[j] in rules and update[i] in rules[update[j]]:
                return False
    return True

def get_middle(update):
    return update[len(update) // 2]

part1 = 0
incorrect_updates = []

for line in updates_lines:
    update = list(map(int, line.split(',')))
    if is_ordered(update):
        part1 += get_middle(update)
    else:
        incorrect_updates.append(update)

print(part1)

def topological_sort(update):
    from functools import cmp_to_key
    
    def compare(a, b):
        if a in rules and b in rules[a]:
            return -1
        if b in rules and a in rules[b]:
            return 1
        return 0
    
    return sorted(update, key=cmp_to_key(compare))

part2 = 0
for update in incorrect_updates:
    sorted_update = topological_sort(update)
    part2 += get_middle(sorted_update)

print(part2)
