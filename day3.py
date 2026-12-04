def a(grid):
    d = len(grid)
    count = 0
    for x in range(d-1):
        for y in range(d-1):
            if grid[x][y]!='#':
                continue
            max_size = min(d-x,d-y)-1
            for size in range(1,max_size+1):
                if grid[x+size][y]=="#" and grid[x][y+size]=="#" and grid[x+size][y+size]=="#":
                    count+=1
    return count

def b(grid):
    d = len(grid)
    count = 0
    for x in range(d-1):
        for y in range(d-1):
            max_size = min(d-x,d-y)-1
            for size in range(1,max_size+1):
                for rot in range(size):
                    if grid[x+rot][y]=="#" and grid[x+size][y+rot]=="#" and grid[x][y+size-rot]=="#" and grid[x+size-rot][y+size]=="#":
                        count+=1
    return count

grid = open("input/3").read().splitlines()
print(a(grid))
print(b(grid))