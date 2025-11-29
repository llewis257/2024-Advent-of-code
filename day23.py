from collections import defaultdict

with open('day23_input.txt') as f:
    lines = [line.strip() for line in f.readlines()]

graph = defaultdict(set)
for line in lines:
    a, b = line.split('-')
    graph[a].add(b)
    graph[b].add(a)

part1 = 0
checked = set()

for node in graph:
    if node.startswith('t'):
        for neighbor1 in graph[node]:
            for neighbor2 in graph[neighbor1]:
                if neighbor2 in graph[node] and neighbor2 != node:
                    triple = tuple(sorted([node, neighbor1, neighbor2]))
                    if triple not in checked:
                        checked.add(triple)
                        part1 += 1

print(part1)

def bron_kerbosch(r, p, x, cliques):
    if not p and not x:
        cliques.append(r)
        return
    
    for v in list(p):
        bron_kerbosch(r | {v}, p & graph[v], x & graph[v], cliques)
        p.remove(v)
        x.add(v)

cliques = []
bron_kerbosch(set(), set(graph.keys()), set(), cliques)

largest_clique = max(cliques, key=len)
part2 = ','.join(sorted(largest_clique))
print(part2)
