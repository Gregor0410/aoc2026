from collections import Counter
x = Counter(int(a) for a  in open("input/1").read().splitlines())
x = sorted(list(x.items()),key=lambda x: x[1])[:3]
print(x[0][0]*x[1][0]*x[2][0])
