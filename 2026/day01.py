from collections import Counter
from math import prod

with open("./day01_input") as f:
    ids = Counter([int(i) for i in f])

# Part 1
print(prod([v for v, _ in ids.most_common(3)]))

# Part 2
sids = sorted(ids.items(), key=lambda i: i[1])
print(prod(i[0] for i in sids[0:3]))
