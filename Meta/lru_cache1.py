"""Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.

Implement the LRUCache class:

LRUCache(int capacity) Initialize the LRU cache with positive size capacity.
int get(int key) Return the value of the key if the key exists, otherwise return -1.
void put(int key, int value) Update the value of the key if the key exists. Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity from this operation, evict the least recently used key.
The functions get and put must each run in O(1) average time complexity."""

"""When asked about threading in the context of an LRU Cache implementation, the interviewer wants to ensure you understand
thread safety and how concurrent access affects your O(1) complexity solution.
A standard LRU cache implemented with a hash map and a doubly linked list is not thread-safe by default. When multiple threads try to get() or put() items simultaneously, they can introduce race conditions that corrupt the internal state of your data structures. 
Here are the key points to cover in your explanation:
1. The Problem: Race Conditions
In a multi-threaded environment, an O(1) LRU cache faces several concurrency issues:

    Data Corruption in the Doubly Linked List: Two threads might try to modify the pointers of the same node simultaneously. For example, if Thread A tries to move a node to the head while Thread B tries to evict that same node from the tail, the list's structure can break.
    Inconsistent State in the Hash Map: Operations that involve checking the map and then modifying the linked list (like put with eviction) are not atomic. A second thread could read the cache's state mid-update, leading to errors (e.g., accessing a node via the map that has already been removed from the list). 

2. The Solution: Synchronization
To make the LRU cache thread-safe, you must protect the critical sections of your code using synchronization primitives, most commonly locks or mutexes. 

    Implement Locks: You should initialize a single lock object within your LRUCache class (e.g., self.lock = threading.Lock() in Python).
    Synchronize get() and put(): You wrap the entire logic of your public get() and put() methods within this lock: """

import threading

# class Node:
#     def __init__(self, key=0, value=0):
#         self.key = key
#         self.value = value
#         self.prev = None
#         self.next = None
        
    
# class LRUCache:
#     def __init__(self, capacity: int):
#         self.capacity = capacity
#         self.cache = {}
#         self.lock = threading.Lock()
        
#         # Create dummy heads and tail nodes
#         self.head = Node()
#         self.tail = Node()
#         self.head.next = self.tail
#         self.tail.prev = self.head
        
#     def _add_node(self, node):
#         """Add node right after head (Most recently used position)"""
#         node.prev = self.head
#         node.next = self.head.next
        
#         self.head.next.prev = node
#         self.head.next = node
        
#     def _remove_node(self, node):
#         """Remove an existing node from the linked list"""
#         prev_node = node.prev
#         next_node = node.next        
#         prev_node.next = next_node
#         next_node.prev = prev_node
        
#     def _move_to_head(self, node):
#         """Move node to end (Mark as most recently used)"""
#         self._remove_node(node)
#         self._add_node(node)
    
#     def _pop_tail(self):
#         """Remove the last node (least recently used)"""
#         last_node = self.tail.prev
#         self._remove_node(last_node)
#         return last_node
    
#     def get(self, key: int):
#         with self.lock:
#             node = self.cache.get(key)
#             if not node:
#                 return -1
        
#             self._move_to_head(node)
#             return node.value
    
#     def put(self, key: int, value: int):
#         with self.lock:
#             node = self.cache.get(key)
        
#             if not node:
#                 new_node = Node(key, value)

#                 if len(self.cache) >= self.capacity:
#                     # Remove the least recently used item
#                     tail = self._pop_tail()
#                     del self.cache[tail.key]
                
#                 self.cache[key] = new_node
#                 self._add_node(new_node)
        
#             else:
#                 # Key exists. Update value and move to the head
#                 node.value = value
#                 self._move_to_head(node)
                
                
class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = self.next = None
    

class DLL:
    def __init__(self):
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        
    def add_node(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
    
    def remove_node(self, node):
        prev_node, next_node = node.prev, node.next
        prev_node.next = next_node
        next_node.prev = prev_node
    
    def move_to_head(self, node):
        self.remove_node(node)
        self.add_node(node)
    
    def pop_tail(self):
        tail_node = self.tail.prev
        self.remove_node(tail_node)
        return tail_node
    

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.dll = DLL()
        self.lock = threading.Lock()
    
    def get(self, key: int) -> int:
        with self.lock:
            if key not in self.cache:
                return -1
            
            node = self.cache[key]
            self.dll.move_to_head(node)
            return node.val
        
    def put(self, key: int, value: int) -> None:
        with self.lock:
            if key in self.cache:
                node = self.cache.get(key)
                node.val = value
                self.dll.move_to_head(node)
            else:
                if len(self.cache) >= self.capacity:
                    tail = self.dll.pop_tail()
                    del self.cache[tail.key]
                
                new_node = Node(key, value)
                self.cache[key] = new_node
                self.dll.add_node(new_node)
    
    # def put(self, key: int, value: int) -> None:
    #     with self.lock:
    #         node = self.cache.get(key)
            
    #         if not node:
    #             new_node = Node(key, value)
                
    #             if len(self.cache) >= self.capacity:
    #                 tail = self.dll.pop_tail()
    #                 del self.cache[tail.key]
                
    #             self.cache[key] = new_node
    #             self.dll.add_node(new_node)
                
    #         else:
    #             node.value = value
    #             self.dll.move_to_head(node)
            

# Example usage
lru = LRUCache(2)
lru.put(1, 1)
lru.put(2, 2)
print(lru.get(1))  # returns 1
lru.put(3, 3)      # evicts key 2
print(lru.get(2))  # returns -1 (not found)
lru.put(4, 4)      # evicts key 1
print(lru.get(1))  # returns -1 (not found)
print(lru.get(3))  # returns 3
print(lru.get(4))  # returns 4

