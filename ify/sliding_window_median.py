"""The median is the middle value in an ordered integer list. If the size of the list is even, there is no middle value. So the median is the mean of the two middle values.

    For examples, if arr = [2,3,4], the median is 3.
    For examples, if arr = [1,2,3,4], the median is (2 + 3) / 2 = 2.5.

You are given an integer array nums and an integer k. There is a sliding window of size k which is moving from the very left of the array to the very right. You can only see the k numbers in the window. Each time the sliding window moves right by one position.

Return the median array for each window in the original array. Answers within 10-5 of the actual value will be accepted."""

import heapq

def medianSlidingWindow(nums, k):
    max_heap = []
    min_heap = []
    
    # Function to balance the heaps
    def balance():
        while len(max_heap) > len(min_heap) + 1:
            heapq.heappush(min_heap, -heapq.heappop(max_heap))
        while len(max_heap) < len(min_heap):
            heapq.heappush(max_heap, -heapq.heappop(min_heap))
            
    def add_num(num):
        if not max_heap or num <= -max_heap[0]:
            heapq.heappush(max_heap, -num)
        else:
            heapq.heappush(min_heap, num)
        balance()
        
    def get_median():
        if k % 2 == 1:
            return -max_heap[0]
        else:
            return (-max_heap[0] + min_heap[0]) / 2
            
    # Initialize the first window
    for i in range(k):
        add_num(nums[i])
        
    # Compute median for all windows
    medians = []
    medians.append(get_median())
        
    # Slide k through the rest of nums
    for i in range(k, len(nums)):
        # Remove outgoing element nums[i - k]
        outgoing = nums[i - k]
        if max_heap and -outgoing in max_heap:
            # The element is in max_heap
            index = max_heap.index(-outgoing)
            max_heap[index] = max_heap[-1]
            max_heap.pop()
            heapq.heapify(max_heap)
        else:
            # The element is in min_heap
            index = min_heap.index(outgoing)
            min_heap[index] = min_heap[-1]
            min_heap.pop()
            heapq.heapify(min_heap)
            
        # Add new element nums[i]
        add_num(nums[i])            
        medians.append(get_median())
            
    return medians

# Example usage
nums = [2147483647,1,2,3,4,5,6,7,2147483647]
k = 2
print(medianSlidingWindow(nums, k))


from sortedcontainers import SortedList

def medianSlidingWindow2(nums, k):
    # Initiate a sorted listt tot keep the current window in sorted order. SortedList suports O(logK) insertion and deletion
    lst = SortedList()
    medians = [] # List to store the median for each window
    
    for i in range(len(nums)):
        lst.add(nums[i]) # Add current element to the sorted list
        
        # If the current window is larger than k, remove the starting num
        if len(lst) > k:
            lst.remove(nums[i - k])
            
        if len(lst) == k:
            if k % 2 == 1:
                median = lst[k // 2]
            else:
                median = (lst[(k // 2) - 1] + lst[k // 2]) / 2
                
            medians.append(median)
            
    return medians

# Example usage
nums = [2147483647,1,2,3,4,5,6,7,2147483647]
k = 2
print(medianSlidingWindow2(nums, k))
