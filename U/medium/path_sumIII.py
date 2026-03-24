"""Given the root of a binary tree and an integer targetSum, return the number of paths where the sum of the values along the path equals targetSum.

The path does not need to start or end at the root or a leaf, but it must go downwards (i.e., traveling only from parent nodes to child nodes)."""

from collections import defaultdict
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def pathSum(root: Optional[TreeNode], targetSum: int) -> int:
    prefix_count = {0: 1}  # Base case

    def dfs(node, curr_sum):
        if not node:
            return 0

        curr_sum += node.val

        # Number of paths ending at this node
        count = prefix_count[curr_sum - targetSum]

        # Add current prefix sum
        prefix_count[curr_sum] = prefix_count.get(curr_sum, 0) + 1

        count += dfs(node.left, curr_sum)
        count += dfs(node.right, curr_sum)

        # Backtrack
        prefix_count[curr_sum] -= 1

        return count

    return dfs(root, 0)
