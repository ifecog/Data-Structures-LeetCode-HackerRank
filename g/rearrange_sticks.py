"""There are n uniquely-sized sticks whose lengths are integers from 1 to n. You want to arrange the sticks such that exactly k sticks are visible from the left. A stick is visible from the left if there are no longer sticks to the left of it.

For example, if the sticks are arranged [1,3,2,5,4], then the sticks with lengths 1, 3, and 5 are visible from the left.
Given n and k, return the number of such arrangements. Since the answer may be large, return it modulo 109 + 7."""

from functools import cache

MOD = 10**9+7

def rearrangeSticks(n: int, k: int) -> int:
    # dp[i][j] is the number of ways to arrange i sticks with exactly j visible from the left
    
    @cache
    def dp(n, k):
        if k < 0 or k > n:
            return 0
        if n == 0:
            return 1 if k == 0 else 0
        
        # Put the shortest stick first
        visible = dp(n-1, k-1)
        
        # Put the shortest stick in any of the other n - 1 positions: it isn't visible
        hidden = (n - 1) * dp(n - 1, k)
        
        return (visible + hidden) % MOD

    return dp(n, k)


print(rearrangeSticks(3, 2))