"""There are N courses, labelled from 1 to N.

We are given relations[i] = [X, Y], representing a prerequisite relationship between course X and course Y: course X has to be studied before course Y.

In one semester you can study any number of courses as long as you have studied all the prerequisites for the course you are studying.

Return the minimum number of semesters needed to study all courses.  If there is no way to study all the courses, return -1."""

from collections import defaultdict, deque

def minSemesters(N, relations):
    # Build the graph and in-degree array
    graph = defaultdict(list)
    in_degree = [0] * (N + 1) # in_degree[i] = number of prerequisites for course i
    
    for pre, course in relations:
        graph[pre].append(course)
        in_degree[course] += 1
        
    # Queue for BFS (topological sort) with courses having no prerequisites
    queue = deque()
    for course in range(1, N + 1):
        if in_degree[course] == 0:
            queue.append(course)
            
    semesters = 0
    studied_courses = 0
            
    # BFS traversal, (each level is a semester)
    while queue:
        for _ in range(len(queue)):
            course = queue.popleft()
            studied_courses += 1
            
            for neighbor in graph[course]:
                in_degree[neighbor] -= 1
                
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
                    
        semesters += 1
        
    return semesters if studied_courses == N else -1


# Example usage
N = 4
relations = [[2,1],[3,1],[1,4]]
print(minSemesters(N, relations))


# 🧠 Time and Space Complexity
# Time: O(N + E) where N is number of courses and E is number of relations.

# Space: O(N + E) for graph and in-degree structures.

