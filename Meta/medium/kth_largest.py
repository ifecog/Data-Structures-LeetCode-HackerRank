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


def kthLargestMultiple(lists, k):
    min_heap = []
    for lst in lists:
        for num in lst:
            heapq.heappush(min_heap, num)
            
            if len(min_heap) > k:
                heapq.heappop(min_heap)
    
    return min_heap[0] if len(min_heap) == k else None

lists = [
    [3, 1, 5],
    [10, 2],
    [7, 6]
]
k = 4
print(kthLargestMultiple(lists, k))


def findKthLargestMultiple(lists, k):
    max_heap = []
    
    # Push the last element of each array (largest-first-approach)
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(
                max_heap, (-lst[-1], i, len(lst)-1)
            )
    
    for _ in range(k-1):
        val, lst_idx, pos = heapq.heappop(max_heap)
        
        if pos > 0:
            heapq.heappush(
                max_heap, (-lists[lst_idx][pos-1], lst_idx, pos-1)
            )
    
    return -max_heap[0][0]


arrays = [
    [1, 5, 9, 21],
    [2, 6, 10, 20],
    [3, 7, 11, 19]
]
k = 3
print(findKthLargestMultiple(arrays, k))