"""The median is the middle value in an ordered integer list. If the size of the list is even, there is no middle value, and the median is the mean of the two middle values.

    For example, for arr = [2,3,4], the median is 3.
    For example, for arr = [2,3], the median is (2 + 3) / 2 = 2.5.

Implement the MedianFinder class:

    MedianFinder() initializes the MedianFinder object.
    void addNum(int num) adds the integer num from the data stream to the data structure.
    double findMedian() returns the median of all elements so far. Answers within 10-5 of the actual answer will be accepted.
"""

import heapq
class MedianFinder:
    def __init__(self):
        self.max_heap = []
        self.min_heap = []
    
    def balance(self):
        while len(self.max_heap) > len(self.min_heap) + 1:
            heapq.heappush(
                self.min_heap, -heapq.heappop(self.max_heap)
            )
        while len(self.max_heap) < len(self.min_heap):
            heapq.heappush(
                self.max_heap, -heapq.heappop(self.min_heap)
            )
    
    def addNum(self, num: int):
        if self.max_heap and num <= -self.max_heap[0]:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)
        self.balance()
    
    def findMedian(self):
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        else:
            return (-self.max_heap[0] + self.min_heap[0]) / 2
        
mf = MedianFinder()
mf.addNum(2)
mf.addNum(3)
print(mf.findMedian())  # Output: 2.5
mf.addNum(4)
print(mf.findMedian())