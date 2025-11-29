with open('day19_input.txt') as f:
    parts = f.read().strip().split('\n\n')
    towels = set(parts[0].split(', '))
    patterns = parts[1].split('\n')

memo = {}

def count_ways(pattern):
    if pattern in memo:
        return memo[pattern]
    
    if not pattern:
        return 1
    
    ways = 0
    for towel in towels:
        if pattern.startswith(towel):
            ways += count_ways(pattern[len(towel):])
    
    memo[pattern] = ways
    return ways

part1 = sum(1 for p in patterns if count_ways(p) > 0)
print(part1)

part2 = sum(count_ways(p) for p in patterns)
print(part2)
