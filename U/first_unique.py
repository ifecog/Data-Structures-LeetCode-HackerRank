"""You have a queue of integers, you need to retrieve the first unique integer in the queue.

Implement the FirstUnique class:

    FirstUnique(int[] nums) Initializes the object with the numbers in the queue.
    int showFirstUnique() returns the value of the first unique integer of the queue, and returns -1 if there is no such integer.
    void add(int value) insert value to the queue.
"""

from collections import defaultdict, deque

class FirstUnique:
    def __init__(self, nums: list[int]):
        self.count = defaultdict(int)
        self.queue = deque()
        
        for num in nums:
            self.add(num)
            
    def showFirstUnique(self):
        # Clean the front of the queue if not unique
        while self.queue and self.count[self.queue[0]] > 1:
            self.queue.popleft()
        return self.queue[0] if self.queue else -1
    
    def add(self, value: int):
        self.count[value] += 1
        if self.count[value] == 1:
            self.queue.append(value)
            
            
# Example usage
firstUnique = FirstUnique([2,3,5])
print(firstUnique.showFirstUnique())  # → 2
firstUnique.add(5)                   # now 5 is no longer unique
print(firstUnique.showFirstUnique())  # → 2
firstUnique.add(2)                   # now 2 is no longer unique
print(firstUnique.showFirstUnique())  # → 3
firstUnique.add(3)                   # now 3 is no longer unique
print(firstUnique.showFirstUnique())  # → -1