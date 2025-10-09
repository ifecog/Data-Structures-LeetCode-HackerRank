"""RandomizedCollection is a data structure that contains a collection of numbers, possibly duplicates (i.e., a multiset). It should support inserting and removing specific elements and also reporting a random element.

Implement the RandomizedCollection class:

    RandomizedCollection() Initializes the empty RandomizedCollection object.
    bool insert(int val) Inserts an item val into the multiset, even if the item is already present. Returns true if the item is not present, false otherwise.
    bool remove(int val) Removes an item val from the multiset if present. Returns true if the item is present, false otherwise. Note that if val has multiple occurrences in the multiset, we only remove one of them.
    int getRandom() Returns a random element from the current multiset of elements. The probability of each element being returned is linearly related to the number of the same values the multiset contains.

You must implement the functions of the class such that each function works on average O(1) time complexity.

Note: The test cases are generated such that getRandom will only be called if there is at least one item in the RandomizedCollection."""

from collections import defaultdict
import random

class RandomizedCollection:
    def __init__(self):
        self.values = []
        self.val_to_indices = defaultdict(set)
        
    def insert(self, val):
        self.values.append(val)
        self.val_to_indices[val].add(len(self.values) - 1)
        
        return len(self.val_to_indices[val]) == 1
    
    def remove(self, val):
        if not self.val_to_indices or val not in self.val_to_indices:
            return False
        
        last_val = self.values[-1]
        idx = self.val_to_indices[val].pop()
        
        self.values[idx] = last_val
        self.val_to_indices[last_val].add(idx)
        
        self.val_to_indices[last_val].discard(len(self.values))
        self.values.pop()
        
        return True
    
    def getRandom(self):
        return random.choice(self.values)
    
randomizedCollection = RandomizedCollection()
print(randomizedCollection.insert(1))   # True
print(randomizedCollection.insert(1))   # False
print(randomizedCollection.insert(2))   # True
print(randomizedCollection.getRandom()) # 1 or 2 (with higher probability for 1)
print(randomizedCollection.remove(1))   # True
print(randomizedCollection.getRandom())
