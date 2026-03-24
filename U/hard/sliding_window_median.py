"""The median is the middle value in an ordered integer list. If the size of the list is even, there is no middle value. So the median is the mean of the two middle values.

    For examples, if arr = [2,3,4], the median is 3.
    For examples, if arr = [1,2,3,4], the median is (2 + 3) / 2 = 2.5.

You are given an integer array nums and an integer k. There is a sliding window of size k which is moving from the very left of the array to the very right. You can only see the k numbers in the window. Each time the sliding window moves right by one position.

Return the median array for each window in the original array. Answers within 10-5 of the actual value will be accepted."""
import heapq
from collections import defaultdict

def medianSlidingWindow(nums, k):
    min_heap = [] # smaller half (-ve values)
    max_heap = [] # larger half
    to_remove = defaultdict(int)
    
    small_size, large_size = 0, 0
    
    def prune(heap, is_max):
        while heap:
            num = -heap[0] if is_max else heap[0]
            if to_remove[num] > 0:
                heapq.heappop(heap)
                to_remove[num] -= 1
                if to_remove[num] == 0:
                    del to_remove[num]
            else:
                break
    
    def balance():
        nonlocal small_size, large_size
        
        if small_size - large_size > 1:
            heapq.heappush(min_heap, -heapq.heappop(max_heap))
            small_size -= 1
            large_size += 1
            prune(max_heap, True)
        if small_size < large_size:
            heapq.heappush(max_heap, -heapq.heappop(min_heap))
            large_size -= 1
            small_size += 1
            prune(min_heap, False)
    
    def push(num):
        nonlocal small_size, large_size
        
        if not max_heap or num <= -max_heap[0]:
            heapq.heappush(max_heap, -num)
            small_size += 1
        else:
            heapq.heappush(min_heap, num)
            large_size += 1
        balance()
        
    def pop(num):
        nonlocal small_size, large_size
        
        to_remove[num] += 1        
        if num <= -max_heap[0]:
            small_size -= 1
            if num == -max_heap[0]:
                prune(max_heap, True)
        else:
            large_size -= 1
            if min_heap and num == min_heap[0]:
                prune(min_heap, False)
        balance()
        
    def get_median():
        if k % 2 == 1:
            return float(-max_heap[0])
        else:
            return (-max_heap[0] + min_heap[0]) / 2.0

    for i in range(k):
        push(nums[i])
    
    medians = [get_median()]
    
    for i in range(k, len(nums)):
        pop(nums[i - k])
        push(nums[i])
        medians.append(get_median())
    
    return medians
        
        
# Example usage
nums = [1,3,-1,-3,5,3,6,7]
k = 3
print(medianSlidingWindow(nums, k))