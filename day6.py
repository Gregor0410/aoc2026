from collections import defaultdict
from functools import reduce
from math import sqrt
from itertools import product
def a(connections):
    adj = defaultdict(set)
    for connection in connections:
        left,right = connection.split("-")
        right = right.split(",")
        for r in right:
            adj[left].add(r)
            adj[r].add(left)
    visited = set()
    corners = [{k} for k,v in adj.items() if len(v)==2]
    while len(corners[0])>0:
        intersection = reduce(lambda x,y:x.intersection(y),corners)
        if len(intersection)>0:
            return intersection.pop()
        for prev in corners:
            visited.update(prev)
            new = set()
            for v in prev:
                new.update(adj[v]-visited)
            prev.clear()
            prev.update(new)
    return 0

def bfs(adj,id,q):
    visited = set()
    prev = {id}
    depth = -1
    while len(prev)>0:
        depth+=1
        visited.update(prev)
        new = set()
        for v in prev:
            if v==q:
                return depth
            new.update(adj[v]-visited)
        prev.clear()
        prev.update(new)
    return -1

def b(connections,coords,q):
    adj = defaultdict(set)
    for connection in connections:
        left,right = connection.split("-")
        right = right.split(",")
        for r in right:
            adj[left].add(r)
            adj[r].add(left)
    corners = [k for k,v in adj.items() if len(v)==2]
    tl = [c for c in corners if bfs(adj,c,"3") - bfs(adj,c,"1")==bfs(adj,"1","3")][0]
    tr = [c for c in corners if bfs(adj,c,"2") - bfs(adj,c,"3")==bfs(adj,"2","3")][0]
    def up(id):
        a = bfs(adj,tl,id)
        b = bfs(adj,tr,id)
        for v in adj[id]:
            if a-bfs(adj,tl,v)+b-bfs(adj,tr,v)==2:
                return v
        return None
    def find_top(id):
        top = id
        while up(top) is not None:
            top=up(top)
        return top
    top = find_top("1")
    while up(top) is not None:
        top=up(top)
    min_y = coords[0][1] - bfs(adj,"1",top)
    min_x = coords[0][0] - bfs(adj,tl,top)
    top=find_top(q)
    x = min_x+bfs(adj,tl,top)
    y = min_y+bfs(adj,top,q)
    return x,y

connections = open("input/6").read().strip().split("\n")
print(a(connections))
print(b(connections,[(47,30),(29,59),(56,35)],"2026"))