maze = [
    [0,0,1,0,0],
    [0,0,1,0,1],
    [1,0,0,0,0],
    [1,1,1,0,1],
    [0,0,0,0,0]
]
start=(0,0)
goal=(4,4)
to_be_visited=[start]
visited=[start]
rows=5
cols=5
parent={}
directions=[(-1,0),(1,0),(0,-1),(0,1)]
while len(to_be_visited)>0:
    current=to_be_visited.pop(0)
    if current==goal:
        break
    r,c=current
    for dr,dc in directions:
        nr=r+dr
        nc=c+dc
        if (0<=nr<rows and 0<=nc<cols and maze[nr][nc]==0 and (nr,nc) not in visited):
            to_be_visited.append((nr,nc))
            visited.append((nr,nc))
            parent[(nr,nc)]=current

path=[]
current=goal
if current in visited:
    while current!=start:
        path.append(current)
        current=parent[current]
    path.append(start)
    path.reverse()
    print("Shortest path from start to goal: ",path)
    print("Path Length:", len(path) - 1)
else:
    print("No path found from start to goal")
