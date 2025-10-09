"""There are n cities. Some of them are connected, while some are not. If city a is connected directly with city b, and city b is connected directly with city c, then city a is connected indirectly with city c.

A province is a group of directly or indirectly connected cities and no other cities outside of the group.

You are given an n x n matrix isConnected where isConnected[i][j] = 1 if the ith city and the jth city are directly connected, and isConnected[i][j] = 0 otherwise.

Return the total number of provinces."""

def findCircleNum(isConnected):
    n = len(isConnected)
    visited = set()
    
    def dfs(city):
        # Visit all directly connected cities from the current city
        for neighbor in range(n):
            if isConnected[city][neighbor] == 1 and neighbor not in visited:
                visited.add(neighbor)
                dfs(neighbor)
                
    provinces = 0
    for i in range(n):
        if i not in visited:
            visited.add(i) # Mark the starting city as visited
            dfs(i) # Explore connected components
            provinces += 1
            
    return provinces


# Example usage
isConnected = [[1,1,0],[1,1,0],[0,0,1]]
print(findCircleNum(isConnected))