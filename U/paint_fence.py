"""There is a  fence with n posts, each post can be painted with one of the k colors.

You have to  paint all the posts such that no more than two adjacent fence posts have the same color.

Return the total number of ways you can paint the fence.

Note:
n and k are non-negative integers."""

# same[i] is the number of ways to paint up to post i if post i has the same color as  post i - 1
# diff[i] is the number of ways to paint up to post i if post i has a different color than post i - 1
# To paint post i, if it has the same colo ar i - 1 then i - 1 must be different from i - 2
# So: same[i] = diff[i - 1]
# Else: diff[i] = (same[i - 1] + diff[i - 1]) * (k - 1) 

def numWays(n, k):
    if n == 0:
        return 0
    if n == 1:
        return k
    
    same = 0
    diff = k
    
    for _ in range(2, n + 1):
        new_same = diff
        new_diff = (same + diff) * (k - 1)
        same, diff = new_same, new_diff
    
    return same + diff

print(numWays(3, 2))