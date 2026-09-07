"""
You are climbing a staircase with n + 1 steps, numbered from 0 to n.

You are also given a 1-indexed integer array costs of length n, where costs[i] is the cost of step i.

From step i, you can jump only to step i + 1, i + 2, or i + 3. The cost of jumping from step i to step j is defined as: costs[j] + (j - i)2

You start from step 0 with cost = 0.

Return the minimum total cost to reach step n.
"""

def minCost(n, costs):
    costs = [0] + costs
    
    a, b, c = float("inf"), float("inf"), 0
    
    for i in range(1, n + 1):
        curr = min(
            c + costs[i] + 1,
            b + costs[i] + 4,
            a + costs[i] + 9
        )
        
        a, b, c = b, c, curr
    
    return c

def minCost1(n, costs):
    costs = [0] + costs
    
    # dp[i] is the minimum cost to reach step i
    dp = [float("inf")] * (n + 1)
    dp[0] = 0
    
    for i in range(1, n + 1):
        for jump in (1, 2, 3):
            prev = i - jump
            if prev >= 0:
                dp[i] = min(
                    dp[i],
                    dp[prev] + costs[i] + jump**2
                )
    
    return dp[n]

costs = [5, 2, 4]
n = 3
print(minCost(n, costs))

# def min_cost_climbing_stairs(cost):    
#     n = len(cost)
    
#     dp = [0] * (n + 1)
#     for i in range(2, n + 1):
#         dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])
        
#     return dp[n]

# cost = [10, 15, 20]
# print(min_cost_climbing_stairs(cost))