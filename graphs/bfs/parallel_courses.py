"""You are given an integer n, which indicates that there are n courses labeled from 1 to n. You are also given an array relations where relations[i] = [prevCoursei, nextCoursei], representing a prerequisite relationship between course prevCoursei and course nextCoursei: course prevCoursei has to be taken before course nextCoursei.

In one semester, you can take any number of courses as long as you have taken all the prerequisites in the previous semester for the courses you are taking.

Return the minimum number of semesters needed to take all courses. If there is no way to take all the courses, return -1.
"""

from collections import defaultdict, deque


def minimumSemesters(n, relations):
    graph = defaultdict(list)
    in_degree = [0] * (n + 1)    
    for prev, nxt in relations:
        graph[prev].append(nxt)
        in_degree[nxt] += 1
        
    # Queue all courses with no prerequisites
    # queue = deque()
    # for course in range(1, n + 1):
    #     if in_degree[course] == 0:
    #         queue.append(course)
    queue = deque([i for i in range(1, n + 1) if in_degree[i] == 0])
            
    semesters = 0
    taken = 0
    
    while queue:
        semesters += 1
        size = len(queue)
        
        for _ in range(size):
            course = queue.popleft()
            taken += 1
            
            for neigh in graph[course]:
                in_degree[neigh] -= 1
                if in_degree[neigh] == 0:
                    queue.append(neigh)
    
    return semesters if taken == n else -1

n = 3
relations = [[1,3],[2,3]]
print(minimumSemesters(n, relations))