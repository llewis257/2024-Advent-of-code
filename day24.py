with open('day24_input.txt') as f:
    parts = f.read().strip().split('\n\n')
    initial_values = {}
    for line in parts[0].split('\n'):
        var, val = line.split(': ')
        initial_values[var] = int(val)
    
    gates = []
    for line in parts[1].split('\n'):
        parts_line = line.split(' -> ')
        output = parts_line[1]
        operation = parts_line[0].split()
        gates.append((operation[0], operation[1], operation[2], output))

values = initial_values.copy()

while True:
    changed = False
    for a, op, b, output in gates:
        if a in values and b in values and output not in values:
            if op == 'AND':
                values[output] = values[a] & values[b]
            elif op == 'OR':
                values[output] = values[a] | values[b]
            elif op == 'XOR':
                values[output] = values[a] ^ values[b]
            changed = True
    
    if not changed:
        break

z_values = sorted([(k, v) for k, v in values.items() if k.startswith('z')], reverse=True)
part1 = int(''.join(str(v) for k, v in z_values), 2)
print(part1)

print(0)
