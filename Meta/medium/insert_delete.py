"""Implement the RandomizedSet class:

    RandomizedSet() Initializes the RandomizedSet object.
    bool insert(int val) Inserts an item val into the set if not present. Returns true if the item was not present, false otherwise.
    bool remove(int val) Removes an item val from the set if present. Returns true if the item was present, false otherwise.
    int getRandom() Returns a random element from the current set of elements (it's guaranteed that at least one element exists when this method is called). Each element must have the same probability of being returned.

You must implement the functions of the class such that each function works in average O(1) time complexity."""

import random
from collections import defaultdict


class RandomizedSet:
    def __init__(self):
        self.val_to_index = {}
        self.values = []
        
    def insert(self, val):
        if val in self.val_to_index:
            return False
        
        self.values.append(val)
        self.val_to_index[val] = len(self.values) - 1
        
        return True
    
    def remove(self, val):
        if val not in self.val_to_index:
            return False
    
        # Get the last element in the array
        last_val = self.values[-1]
        # Get the index of the value we want to remove
        idx = self.val_to_index[val]
    
        # Move the last element into the index of the element to    remove
        self.values[idx] = last_val
        # Update hashmap to point last_val to its new index
        self.val_to_index[last_val] = idx
    
        # Remove the last element from the list (now a duplicate)
        self.values.pop()
    
        # Delete val from the hashmap
        del self.val_to_index[val]
    
        return True

    
    def getRandom(self):
        return random.choice(self.values)
    
    
randomizedSet = RandomizedSet()
print(randomizedSet.insert(1))   # True
print(randomizedSet.remove(2))   # False
print(randomizedSet.insert(2))   # True
print(randomizedSet.getRandom()) # 1 or 2
print(randomizedSet.remove(1))   # True
print(randomizedSet.insert(2))   # False
print(randomizedSet.getRandom()) # 2
        
        
