with open('day21_input.txt') as f:
    codes = [line.strip() for line in f.readlines()]

numpad = {
    '7': (0, 0), '8': (0, 1), '9': (0, 2),
    '4': (1, 0), '5': (1, 1), '6': (1, 2),
    '1': (2, 0), '2': (2, 1), '3': (2, 2),
    '0': (3, 1), 'A': (3, 2)
}

dirpad = {
    '^': (0, 1), 'A': (0, 2),
    '<': (1, 0), 'v': (1, 1), '>': (1, 2)
}

memo = {}

def shortest_path(pad, start, end):
    if start == end:
        return 'A'
    
    sr, sc = pad[start]
    er, ec = pad[end]
    
    dr = er - sr
    dc = ec - sc
    
    path = ''
    if dr < 0:
        path += '^' * (-dr)
    else:
        path += 'v' * dr
    
    if dc < 0:
        path += '<' * (-dc)
    else:
        path += '>' * dc
    
    path += 'A'
    return path

def expand(code, pad, depth):
    if depth == 0:
        return len(code)
    
    if (code, depth) in memo:
        return memo[(code, depth)]
    
    current = 'A'
    total = 0
    
    for char in code:
        path = shortest_path(pad, current, char)
        total += expand(path, dirpad, depth - 1)
        current = char
    
    memo[(code, depth)] = total
    return total

part1 = 0
for code in codes:
    numeric = int(''.join(c for c in code if c.isdigit()))
    length = expand(code, numpad, 2)
    part1 += numeric * length

print(part1)

memo.clear()
part2 = 0
for code in codes:
    numeric = int(''.join(c for c in code if c.isdigit()))
    length = expand(code, numpad, 25)
    part2 += numeric * length

print(part2)
