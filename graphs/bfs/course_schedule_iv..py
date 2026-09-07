"""There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course ai first if you want to take course bi.

For example, the pair [0, 1] indicates that you have to take course 0 before you can take course 1.
Prerequisites can also be indirect. If course a is a prerequisite of course b, and course b is a prerequisite of course c, then course a is a prerequisite of course c.

You are also given an array queries where queries[j] = [uj, vj]. For the jth query, you should answer whether course uj is a prerequisite of course vj or not.

Return a boolean array answer, where answer[j] is the answer to the jth query."""
from collections import defaultdict, deque


def checkIfPrerequisite(numCourses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:
    graph = defaultdict(list)
    in_degree = [0] * numCourses
    for a, b in prerequisites:
        graph[a].append(b)
        in_degree[b] += 1
        
    queue = deque([i for i in range(numCourses) if in_degree[i] == 0])
    topo_order = []
    
    while queue:
        course = queue.popleft()
        topo_order.append(course)
        
        for neigh in graph[course]:
            in_degree[neigh] -= 1
            if in_degree[neigh] == 0:
                queue.append(neigh)
    
    # DP: reachable[i] is the set of courses that are prerequisites of i
    reachable = [set() for _ in range(numCourses)]
    
    for node in topo_order:
        for neigh in graph[node]:
            reachable[neigh].add(node)
            reachable[neigh].update(reachable[node])
    
    return [u in reachable[v] for u, v in queries]


numCourses = 2
prerequisites = [[1,0]]
queries = [[0,1],[1,0]]
print(checkIfPrerequisite(numCourses, prerequisites, queries))