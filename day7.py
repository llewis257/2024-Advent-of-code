def can_reach(target, numbers):
    if len(numbers) == 1:
        return numbers[0] == target
    
    for i in range(1, len(numbers)):
        left = numbers[:i]
        right = numbers[i:]
        
        add_result = left[-1] + right[0]
        mul_result = left[-1] * right[0]
        
        if can_reach(target, left[:-1] + [add_result] + right[1:]):
            return True
        if can_reach(target, left[:-1] + [mul_result] + right[1:]):
            return True
    
    return False

def can_reach_concat(target, numbers):
    if len(numbers) == 1:
        return numbers[0] == target
    
    for i in range(1, len(numbers)):
        left = numbers[:i]
        right = numbers[i:]
        
        add_result = left[-1] + right[0]
        mul_result = left[-1] * right[0]
        concat_result = int(str(left[-1]) + str(right[0]))
        
        if can_reach_concat(target, left[:-1] + [add_result] + right[1:]):
            return True
        if can_reach_concat(target, left[:-1] + [mul_result] + right[1:]):
            return True
        if can_reach_concat(target, left[:-1] + [concat_result] + right[1:]):
            return True
    
    return False

with open('day7_input.txt') as f:
    lines = f.read().strip().split('\n')

part1 = 0
part2 = 0

for line in lines:
    target, nums_str = line.split(': ')
    target = int(target)
    numbers = list(map(int, nums_str.split()))
    
    if can_reach(target, numbers):
        part1 += target
    
    if can_reach_concat(target, numbers):
        part2 += target

print(part1)
print(part2)
