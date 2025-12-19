
import heapq
from puzzle import get_neighbors, heuristic

def greedy(start, goal):
    pq = [(heuristic(start, goal), start, [])]
    visited = set()

    while pq:
        h, state, path = heapq.heappop(pq)
        if state == goal:
            return path + [state]

        if state not in visited:
            visited.add(state)
            for n in get_neighbors(state):
                heapq.heappush(pq, (heuristic(n, goal), n, path + [state]))
    return None
