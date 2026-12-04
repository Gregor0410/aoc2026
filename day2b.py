from collections import Counter
colors = "rvbgyo"
program = open("input/2").read().splitlines()[0]
counts = Counter(program)
dist = 0
next = 0
for c in colors:
    if c not in counts:
        next+=1
    else:
        if next >0:
            dist += next + 6*(counts[c]-1)
        else:
            dist += 6*counts[c]
        next = 0
print(dist)