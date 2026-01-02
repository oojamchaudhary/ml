import numpy as np
from queue import PriorityQueue

def heuristic(s, g):
    return np.sum(s != g)

def moves(s):
    x, y = np.argwhere(s == 0)[0]
    for dx, dy in [(0,1),(0,-1),(1,0),(-1,0)]:
        nx, ny = x+dx, y+dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            n = s.copy()
            n[x,y], n[nx,ny] = n[nx,ny], n[x,y]
            yield n

def astar(start, goal):
    pq = PriorityQueue()
    counter = 0
    pq.put((heuristic(start, goal), counter, 0, start, None))
    visited = {}

    while not pq.empty():
        f, _, g, s, p = pq.get()
        if tuple(s.flatten()) in visited: continue
        visited[tuple(s.flatten())] = p

        if np.array_equal(s, goal):
            path = []
            while s is not None:
                path.append(s)
                s = visited[tuple(s.flatten())]
            return path[::-1]

        for n in moves(s):
            counter += 1
            pq.put((g+1+heuristic(n,goal), counter, g+1, n, s))
    return None

# Initial & Goal states
start = np.array([[2,8,1],[0,4,3],[7,6,5]])
goal  = np.array([[1,2,3],[8,0,4],[7,6,5]])

path = astar(start, goal)

# Output
if path:
    for p in path: print(p, "\n")
    print("Number of moves:", len(path)-1)
else:
    print("No solution found")
