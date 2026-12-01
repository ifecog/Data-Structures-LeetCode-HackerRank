"""Given an integer array nums and an integer k, return the kth largest element in the array.

Note that it is the kth largest element in the sorted order, not the kth distinct element.

Can you solve it without sorting?"""

import heapq


def findKthLargest(nums, k):
    # Use a min heap to store the kth largest element
    min_heap = []
    for num in nums:
        heapq.heappush(min_heap, num)
        
        # If the heap grows beyond size k, remove the smallest
        if len(min_heap) > k:
            heapq.heappop(min_heap)
            
    return min_heap[0]

# Example usage
nums = [3,2,1,5,6,4]
k = 2
print(findKthLargest(nums, k))