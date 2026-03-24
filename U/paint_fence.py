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
    # Edge cases
    if n == 0:
        return 0
    if n == 1:
        return k  # Can paint single post any of k colors
    
    # Initial state for post 1
    same = 0  # No previous post to match
    diff = k  # Can choose any of k colors
    
    # Build up solutions for posts 2 through n
    for i in range(2, n + 1):
        # Ways to paint post i SAME as post i-1
        # Only possible if posts i-2 and i-1 are different
        new_same = diff
        
        # Ways to paint post i DIFFERENT from post i-1
        # Can extend any sequence, with (k-1) color choices
        new_diff = (same + diff) * (k - 1)
        
        # Update for next iteration
        same, diff = new_same, new_diff
    
    # Total ways = sequences ending with same + sequences ending with different
    return same + diff

print(numWays(3, 2))