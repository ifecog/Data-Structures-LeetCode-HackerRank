"""You have a queue of integers, you need to retrieve the first unique integer in the queue.

Implement the FirstUnique class:

FirstUnique(int[] nums) Initializes the object with the numbers in the queue.
int showFirstUnique() returns the value of the first unique integer of the queue, and returns -1 if there is no such integer.
void add(int value) insert value to the queue.
"""

class Node:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None
        
class FirstUnique:
    def __init__(self, nums: list[int]):
        self.count = {}          # value -> frequency
        self.nodes = {}          # value -> node (if unique)
        
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        
        for num in nums:
            self.add(num)
        
    def _add_node(self, node):
        # Append to tail
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node
        
    def _remove_node(self, node):
        # Remove from list
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
    
    def showFirstUnique(self):
        if self.head.next == self.tail:
            return -1
        return self.head.next.val
    
    def add(self, value):
        if value not in self.count:
            self.count[value] = 1
            node = Node(value)
            self.nodes[value] = node
            self._add_node(node)
        else:
            self.count[value] += 1
            if self.count[value] == 2:
                node = self.nodes.pop(value, None)
                if node:
                    self._remove_node(node)
                    
                    
firstUnique = FirstUnique([2, 3, 5])

print(firstUnique.showFirstUnique())  # returns 2

firstUnique.add(5)                   # queue: [2, 3, 5, 5]
print(firstUnique.showFirstUnique())  # returns 2

firstUnique.add(2)                   # queue: [2, 3, 5, 5, 2]
print(firstUnique.showFirstUnique())  # returns 3

firstUnique.add(3)                   # queue: [2, 3, 5, 5, 2, 3]
print(firstUnique.showFirstUnique())  # returns -1
