def is_safe(levels):
    if len(levels) < 2:
        return True
    
    diffs = [levels[i+1] - levels[i] for i in range(len(levels)-1)]
    
    all_increasing = all(1 <= d <= 3 for d in diffs)
    all_decreasing = all(-3 <= d <= -1 for d in diffs)
    
    return all_increasing or all_decreasing

def is_safe_with_dampener(levels):
    if is_safe(levels):
        return True
    
    for i in range(len(levels)):
        modified = levels[:i] + levels[i+1:]
        if is_safe(modified):
            return True
    return False

with open('day2_input.txt') as f:
    reports = [list(map(int, line.split())) for line in f.read().strip().split('\n')]

part1 = sum(1 for report in reports if is_safe(report))
print(part1)

part2 = sum(1 for report in reports if is_safe_with_dampener(report))
print(part2)
