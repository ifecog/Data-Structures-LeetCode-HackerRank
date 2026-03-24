"""We are playing the Guessing Game. The game will work as follows:

I pick a number between 1 and n.
You guess a number.
If you guess the right number, you win the game.
If you guess the wrong number, then I will tell you whether the number I picked is higher or lower, and you will continue guessing.
Every time you guess a wrong number x, you will pay x dollars. If you run out of money, you lose the game.
Given a particular n, return the minimum amount of money you need to guarantee a win regardless of what number I pick.
"""
# This is a minimax dynamic programming question
# dp[1][r] is the money needed to guarantee a win if the number is in range [1, r]
# dp[1][1] = 0 (only one number... no cost)

def getMoneyAmount(n: int) -> int:
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    
    # length is the size of the interval
    for length in range(2, n + 1):
        for left in range(1, n - length + 2):
            right = left + length - 1
            dp[left][right] = float('inf')
            
            for guess in range(left, right + 1):
                cost = guess + max(
                    dp[left][guess-1] if guess - 1 >= left else 0,
                    dp[guess+1][right] if guess + 1 <= right else 0
                )
                dp[left][right] = min(dp[left][right], cost)
    
    return dp[1][n]