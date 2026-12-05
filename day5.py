from itertools import product
from collections import defaultdict
def a(buttons):
    numbers = {0}
    for program in product(buttons,repeat=3):
        n = 0
        for i in program:
            if i=="[bksp]":
                n = n//10
            elif i=="[oct]":
                n = int(oct(n)[2:])
            elif i[1]=="/":
                n //= int(i[2])
            elif i[1]=="*":
                n *= int(i[2])
            elif i[2]=="-":
                n = int(str(n).replace(i[1],i[4]))
            else:
                n=n*10 + int(i[1])
            numbers.add(n)
    return sum(numbers)

def b(buttons):
    reachable = {0}
    prev = {0}
    while len(prev)>0:
        new = set()
        for n in prev:
            for i in buttons:
                m=0
                if i=="[bksp]":
                    m = n//10
                elif i=="[oct]":
                    m = int(oct(n)[2:])
                elif i[1]=="/":
                    m = n//int(i[2])
                elif i[1]=="*":
                    m = n*int(i[2])
                elif i[2]=="-":
                    m = int(str(n).replace(i[1],i[4]))
                else:
                    m=n*10 + int(i[1])
                new.add(m)
        prev = set(x for x in new if x not in reachable and x<10_000)
        reachable.update(prev)
    return sum(reachable)

buttons = open("input/5").read().split(" ")
print(a(buttons))
print(b(buttons))