"""You are given an integer array nums and an integer k.

Find the longest subsequence of nums that meets the following requirements:

The subsequence is strictly increasing and
The difference between adjacent elements in the subsequence is at most k.
Return the length of the longest subsequence that meets the requirements.

A subsequence is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements."""

class SegmentTree:
    def __init__(self, n):
        self.n = n
        # Use a power of 2 for the tree size or 4 * n
        self.tree = [0] * (4 * n)

    def update(self, i, val, node, start, end):
        if start == end:
            self.tree[node] = max(self.tree[node], val)
            return
        
        mid = (start + end) // 2
        if i <= mid:
            self.update(i, val, 2 * node, start, mid)
        else:
            self.update(i, val, 2 * node + 1, mid + 1, end)
        
        self.tree[node] = max(self.tree[2 * node], self.tree[2 * node + 1])

    def query(self, l, r, node, start, end):
        if r < start or end < l:
            return 0
        if l <= start and end <= r:
            return self.tree[node]
        
        mid = (start + end) // 2
        p1 = self.query(l, r, 2 * node, start, mid)
        p2 = self.query(l, r, 2 * node + 1, mid + 1, end)
        return max(p1, p2)

class Solution:
    def lengthOfLIS(self, nums: list[int], k: int) -> int:
        if not nums:
            return 0
            
        max_val = max(nums)
        # Segment Tree for range [0, max_val]
        st = SegmentTree(max_val)
        ans = 0

        for x in nums:
            # The range we care about is [max(1, x-k), x-1]
            left = max(1, x - k)
            right = x - 1
            
            best = 0
            if left <= right:
                # Proper range max query
                best = st.query(left, right, 1, 0, max_val)
            
            curr = best + 1
            st.update(x, curr, 1, 0, max_val)
            ans = max(ans, curr)

        return ans

sol = Solution()
nums = [1, 5, 3, 4, 2, 6]
k = 2
print(sol.lengthOfLIS(nums, k))  # Output: 4
