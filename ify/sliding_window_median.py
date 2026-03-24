"""The median is the middle value in an ordered integer list. If the size of the list is even, there is no middle value. So the median is the mean of the two middle values.

    For examples, if arr = [2,3,4], the median is 3.
    For examples, if arr = [1,2,3,4], the median is (2 + 3) / 2 = 2.5.

You are given an integer array nums and an integer k. There is a sliding window of size k which is moving from the very left of the array to the very right. You can only see the k numbers in the window. Each time the sliding window moves right by one position.

Return the median array for each window in the original array. Answers within 10-5 of the actual value will be accepted."""

import heapq
from collections import defaultdict

def medianSlidingWindow(nums, k):
    if not nums or k == 0:
        return []

    min_heap = []
    max_heap = []
    to_remove = defaultdict(int) # Track elements to be removed (lazy deletion)

    def prune(heap, is_max_heap=False):
        """Remove marked elements from heap top"""
        while heap:
            if is_max_heap:
                num = -heap[0]
            else:
                num = heap[0]

            if to_remove[num] > 0:
                heapq.heappop(heap)
                to_remove[num] -= 1
                if to_remove[num] == 0:
                    del to_remove[num]
            else:
                break

    def balance():
        while len(max_heap) - len(min_heap) > 1:
            heapq.heappush(min_heap, -heapq.heappop(max_heap))
            prune(max_heap, True)
        while len(min_heap) > len(max_heap):
            heapq.heappush(max_heap, -heapq.heappop(min_heap))
            prune(min_heap, False)

        # Clean tops of both heaps
        prune(max_heap, True)
        prune(min_heap, False)

    def push(num):
        if not max_heap or num <= -max_heap[0]:
            heapq.heappush(max_heap, -num)
        else:
            heapq.heappush(min_heap, num)
        balance()

    def pop(num):
        to_remove[num] += 1
        if num <= -max_heap[0]:
            # Should be in max heap
            if num == -max_heap[0]:
                prune(max_heap, True)
        else:
            # Should be in min heap
            if min_heap and num == min_heap[0]:
                prune(min_heap, False)
        balance()

    def get_median():
        if k % 2 == 1:
            return float(-max_heap[0])
        else:
            return (-max_heap[0] + min_heap[0]) / 2.0

    # Build first window
    for i in range(k):
        push(nums[i])

    medians = [get_median()]

    for i in range(k, len(nums)):
        # Remove elements leaving the window
        pop(nums[i - k])
        # Add new element
        push(nums[i])
        medians.append(get_median())

    return medians

# Example usage
nums = [2147483647,1,2,3,4,5,6,7,2147483647]
k = 2
print(medianSlidingWindow(nums, k))


# from sortedcontainers import SortedList

# def medianSlidingWindow2(nums, k):
#     # Initiate a sorted listt tot keep the current window in sorted order. SortedList suports O(logK) insertion and deletion
#     lst = SortedList()
#     medians = [] # List to store the median for each window
    
#     for i in range(len(nums)):
#         lst.add(nums[i]) # Add current element to the sorted list
        
#         # If the current window is larger than k, remove the starting num
#         if len(lst) > k:
#             lst.remove(nums[i - k])
            
#         if len(lst) == k:
#             if k % 2 == 1:
#                 median = lst[k // 2]
#             else:
#                 median = (lst[(k // 2) - 1] + lst[k // 2]) / 2
                
#             medians.append(median)
            
#     return medians

# # Example usage
# nums = [2147483647,1,2,3,4,5,6,7,2147483647]
# k = 2
# print(medianSlidingWindow2(nums, k))
