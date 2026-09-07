"""You are painting a fence of n posts with k different colors. You must paint the posts following these rules:

Every post must be painted exactly one color.
There cannot be three or more consecutive posts with the same color.
Given the two integers n and k, return the number of ways you can paint the fence."""

"""For every new post, there are only two possibilities:

The current post has the same color as the previous one.
The current post has a different color from the previous one.

We'll track the number of ways for each case.

DP States

Let:

same = number of ways where the last two posts have the same color.
diff = number of ways where the last two posts have different colors.

ans = same + diff

base case: n = 0, return 0; n = 1, return k; n = 2, return k*k

Set up the picture
You're standing at post i, about to paint it. You already painted posts 1 through i-1. The only rule is: no three consecutive posts can share the same color.
Because of that rule, the only thing you need to know about the past is: did post i-2 and post i-1 match?
That's it. Not the actual colors. Just whether the last two matched or not. Everything else is irrelevant.
So you track two numbers:

same = number of ways to paint up to post i-1 where the last two posts match.
diff = number of ways to paint up to post i-1 where the last two posts differ.


Transition for new_same
new_same = number of ways where post i-1 and post i are the same color.
For post i to match post i-1, you need two things to be true simultaneously:
First — post i-2 and post i-1 must have been different. Why? Because if post i-2 and post i-1 were already the same, and now post i also matches, that's three in a row — which is forbidden. So you can only arrive at new_same from a diff state.
Second — you paint post i the exact same color as post i-1. There's only one such color. So you have no choices here — just 1 way to extend each diff arrangement.
Putting it together:
new_same = diff × 1 = diff

Transition for new_diff
new_diff = number of ways where post i-1 and post i are different colors.
For post i to differ from post i-1, you can come from either state — it doesn't matter whether the previous two matched or not, because you're breaking any potential streak right now.
So the total number of arrangements you can extend is same + diff — all of them.
For each of those arrangements, you paint post i any color except the color of post i-1. That gives k-1 choices.
new_diff = (same + diff) × (k - 1)

Side by side
new_same = diff                      # must come from diff, only 1 color choice
new_diff = (same + diff) × (k - 1)  # can come from either, k-1 color choices
And the answer at any point is same + diff — the total ways across both cases.

"""

def numWays(n, k):
    if n == 0:
        return 0
    if n == 1:
        return k
    if n == 2:
        return k*k
    
    same = k
    diff = k * (k - 1)
    
    for _ in range(3, n + 1):
        same, diff = diff, (same + diff) * (k - 1)
        
    return same + diff


print(numWays(3, 2))