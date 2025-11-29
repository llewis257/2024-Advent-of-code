with open('day22_input.txt') as f:
    initial_secrets = [int(line.strip()) for line in f.readlines()]

def next_secret(secret):
    secret = ((secret * 64) ^ secret) % 16777216
    secret = ((secret // 32) ^ secret) % 16777216
    secret = ((secret * 2048) ^ secret) % 16777216
    return secret

part1 = 0
sequence_prices = {}

for initial in initial_secrets:
    secret = initial
    prices = [secret % 10]
    
    for _ in range(2000):
        secret = next_secret(secret)
        prices.append(secret % 10)
    
    part1 += secret
    
    seen_sequences = set()
    for i in range(1, len(prices)):
        if i >= 4:
            seq = (prices[i-3] - prices[i-4], prices[i-2] - prices[i-3], 
                   prices[i-1] - prices[i-2], prices[i] - prices[i-1])
            
            if seq not in seen_sequences:
                seen_sequences.add(seq)
                if seq not in sequence_prices:
                    sequence_prices[seq] = 0
                sequence_prices[seq] += prices[i]

print(part1)

part2 = max(sequence_prices.values()) if sequence_prices else 0
print(part2)
