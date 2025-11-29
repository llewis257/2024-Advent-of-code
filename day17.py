with open('day17_input.txt') as f:
    lines = f.read().strip().split('\n')

a = int(lines[0].split(': ')[1])
b = int(lines[1].split(': ')[1])
c = int(lines[2].split(': ')[1])
program = list(map(int, lines[4].split(': ')[1].split(',')))

def run_program(a_val, b_val, c_val, prog):
    a, b, c = a_val, b_val, c_val
    pc = 0
    output = []
    
    while pc < len(prog):
        opcode = prog[pc]
        operand = prog[pc + 1]
        
        def combo(op):
            if op <= 3:
                return op
            elif op == 4:
                return a
            elif op == 5:
                return b
            elif op == 6:
                return c
            return 0
        
        if opcode == 0:
            a = a >> combo(operand)
        elif opcode == 1:
            b = b ^ operand
        elif opcode == 2:
            b = combo(operand) % 8
        elif opcode == 3:
            if a != 0:
                pc = operand
                continue
        elif opcode == 4:
            b = b ^ c
        elif opcode == 5:
            output.append(combo(operand) % 8)
        elif opcode == 6:
            b = a >> combo(operand)
        elif opcode == 7:
            c = a >> combo(operand)
        
        pc += 2
    
    return output

part1_output = run_program(a, b, c, program)
part1 = ','.join(map(str, part1_output))
print(part1)

for a_candidate in range(1000000):
    output = run_program(a_candidate, 0, 0, program)
    if output == program:
        print(a_candidate)
        break
