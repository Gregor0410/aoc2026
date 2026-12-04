def a(codes):
    total = 0
    for code in codes:
        best = len(code)
        for i in range(1,len(code)):
            instructions = list(code[:i])
            for j,c in enumerate(code):
                if c=="?":
                    continue
                d = instructions[j%i]
                if c!=d and d=="?":
                    instructions[j%i] = c
                if c!=instructions[j%i]:
                    break
            else:
                best=i
                break
        total+=best
    return total

codes = open("input/4").read().split("\n")
print(a(codes))
print(a(["".join(codes)]))


        