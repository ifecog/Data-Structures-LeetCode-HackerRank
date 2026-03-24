"""There is a row of n houses, where each house can be painted one of three colors: red, blue, or green. The cost of painting each house with a certain color is different. You have to paint all the houses such that no two adjacent houses have the same color.

The cost of painting each house with a certain color is represented by an n x 3 cost matrix costs.

For example, costs[0][0] is the cost of painting house 0 with the color red; costs[1][2] is the cost of painting house 1 with color green, and so on...
Return the minimum cost to paint all houses.

 """
 
#  dp[i][j] is the min cost to paint house i with color j
# cost[i][j] += cost[i-1][j+1], cost[i-1][j+2]

# dp[i][j] = cost[i][j] + min(dp[i-1][x] where x != j)

def minCostII(costs):
    if not costs:
        return 0
    
    n, k = len(costs), len(costs[0])
    
    prev_min, prev_sec_min, prev_min_idx = 0, 0, -1

    for i in range(n):
        curr_min, curr_sec_min, curr_min_idx = float('inf'), float('inf'), -1
        
        for j in range(k):
            cost = costs[i][j] + (prev_sec_min if j == prev_min_idx else prev_min)
            
            if cost < curr_min:
                curr_sec_min, curr_min = curr_min, cost
                curr_min_idx = j
            elif cost < curr_sec_min:
                curr_sec_min = cost
        
        prev_min, prev_sec_min, prev_min_idx = curr_min, curr_sec_min, curr_min_idx
    
    return prev_min


def minCost(costs):
    if not costs:
        return 0
    
    n = len(costs)
    
    for i in range(1, n):
        costs[i][0] += min(costs[i-1][1], costs[i-1][2])
        costs[i][1] += min(costs[i-1][0], costs[i-1][2])
        costs[i][2] += min(costs[i-1][0], costs[i-1][1])
    
    return min(costs[n-1])