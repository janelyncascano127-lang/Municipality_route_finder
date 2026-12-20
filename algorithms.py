"""BFS and DFS written from scratch (no pathfinding libraries).

Both return (route, visited_count). route is None when no route exists.
"""
from collections import deque


def bfs(graph, start, goal):
    """Breadth-first search: explores level by level, so the route found has
    the FEWEST edges."""
    if start == goal:
        return [start], 1
    parent = {start: None}
    queue = deque([start])
    visited_count = 0
    while queue:
        current = queue.popleft()
        visited_count += 1
        for nxt in graph.neighbors(current):
            if nxt not in parent:
                parent[nxt] = current
                if nxt == goal:
                    return _rebuild(parent, goal), visited_count
                queue.append(nxt)
    return None, visited_count


def dfs(graph, start, goal):
    """Depth-first search (iterative, explicit stack): follows one branch as far
    as it goes before backtracking. Finds a VALID route, not necessarily the shortest."""
    stack = [(start, [start])]
    visited = set()
    visited_count = 0
    while stack:
        current, path = stack.pop()
        if current in visited:
            continue
        visited.add(current)
        visited_count += 1
        if current == goal:
            return path, visited_count
        # reversed() so the alphabetically-first neighbour is explored first
        for nxt in reversed(graph.neighbors(current)):
            if nxt not in visited:
                stack.append((nxt, path + [nxt]))
    return None, visited_count


def _rebuild(parent, goal):
    route = []
    node = goal
    while node is not None:
        route.append(node)
        node = parent[node]
    return route[::-1]


ALGORITHMS = {"1": ("BFS", bfs), "2": ("DFS", dfs)}

