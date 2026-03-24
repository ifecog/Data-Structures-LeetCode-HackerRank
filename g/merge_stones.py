"""There are n piles of stones arranged in a row. The ith pile has stones[i] stones.

A move consists of merging exactly k consecutive piles into one pile, and the cost of this move is equal to the total number of stones in these k piles.

Return the minimum cost to merge all piles of stones into one pile. If it is impossible, return -1."""

"""
dp[i][j] is the min cost to merge pilles from index (i, j) into as few piles as possible

Prefix sum for fast range sums
sum(i, j) = stones[i] + ... + stones[j]

DP transition: We split  [i...j] into 2 parts
dp[i][j] = min over m -> dp[i][m] + dp[m+1][j]
"""

def mergeStones(stones: list[int], k: int) -> int:
    n = len(stones)
    if n == 1:
        return 0
    
    if k > n:
        return -1

    # Feasibility check
    if (n - 1) % (k - 1) != 0:
        return -1
    
    # Prefix sum
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + stones[i]
    print(prefix)
        
    def range_sum(i, j):
        return prefix[j + 1] - prefix[i]
    
    dp = [[0] * n for _ in range(n)]
    
    # Length from k to n
    for length in range(k, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')
            
            # Try valid splits
            for m in range(i, j, k-1):
                dp[i][j] = min(dp[i][j], dp[i][m] + dp[m+1][j])
                
            # If can merge into one pile, add sum
            if (j - i) % (k - 1) == 0:
                dp[i][j] += range_sum(i, j)
    
    return dp[0][n-1]


stones = [3,2,4,1]
k = 2
print(mergeStones(stones, k))