# Check if a number is a sum of the powers of 3
def check_powers_of_three(n):
    # Check if the base 3 representation of n contains only 0s and 1s
    while n > 0:
        if n % 3 == 2:
            return False
        
        n //= 3
    
    return True 


print(check_powers_of_three(12))  # True, because 12 = 9 + 3
print(check_powers_of_three(6))  # True, because 91 = 81 + 9 + 1


# def is_power_of_four(n):
#     if n <= 0:
#         return False
    
#     while n % 4 == 0:
#         n //= 4
    
#     return n == 1

# # Example usage:
# print(is_power_of_four(16)) 
# print(is_power_of_four(15)) 

"""
GENERAL COMPUTER SCIENCE CONCEPTS - INTERVIEW GUIDE
===================================================

These concepts are language-agnostic and fundamental to backend engineering.
Understanding these will help you in technical discussions and system design.
"""

import threading
import time
from collections import defaultdict, deque
from typing import List, Dict, Optional, Tuple
import heapq
import bisect

# =============================================================================
# 1. CONCURRENCY & PARALLELISM CONCEPTS
# =============================================================================

print("=" * 60)
print("1. CONCURRENCY & PARALLELISM CONCEPTS")
print("=" * 60)

# Race Conditions and Thread Safety
class ThreadSafetyDemo:
    """Demonstrate race conditions and how to avoid them"""
    
    def __init__(self):
        self.counter = 0
        self.lock = threading.Lock()
        self.safe_counter = 0
    
    def unsafe_increment(self):
        """Unsafe increment - can cause race conditions"""
        current = self.counter
        time.sleep(0.0001)  # Simulate some processing
        self.counter = current + 1
    
    def safe_increment(self):
        """Thread-safe increment using locks"""
        with self.lock:
            current = self.safe_counter
            time.sleep(0.0001)  # Simulate some processing
            self.safe_counter = current + 1
    
    def demonstrate_race_condition(self):
        """Show race condition in action"""
        threads = []
        
        # Start 10 threads doing unsafe increments
        for _ in range(10):
            t = threading.Thread(target=self.unsafe_increment)
            threads.append(t)
            t.start()
        
        # Wait for all threads to complete
        for t in threads:
            t.join()
        
        print(f"Unsafe counter (expected 10): {self.counter}")
        
        # Now do safe increments
        threads = []
        for _ in range(10):
            t = threading.Thread(target=self.safe_increment)
            threads.append(t)
            t.start()
        
        for t in threads:
            t.join()
        
        print(f"Safe counter (expected 10): {self.safe_counter}")

# Deadlock Prevention
class DeadlockDemo:
    """Demonstrate deadlock and prevention strategies"""
    
    def __init__(self):
        self.lock1 = threading.Lock()
        self.lock2 = threading.Lock()
        self.resource1 = "Resource 1"
        self.resource2 = "Resource 2"
    
    def worker1_deadlock_prone(self):
        """Worker that can cause deadlock"""
        print("Worker 1: Acquiring lock1")
        with self.lock1:
            print("Worker 1: Got lock1, processing...")
            time.sleep(0.1)
            print("Worker 1: Trying to acquire lock2")
            with self.lock2:
                print("Worker 1: Got both locks!")
    
    def worker2_deadlock_prone(self):
        """Worker that can cause deadlock"""
        print("Worker 2: Acquiring lock2")
        with self.lock2:
            print("Worker 2: Got lock2, processing...")
            time.sleep(0.1)
            print("Worker 2: Trying to acquire lock1")
            with self.lock1:
                print("Worker 2: Got both locks!")
    
    def worker1_deadlock_free(self):
        """Worker with consistent lock ordering"""
        print("Worker 1: Acquiring locks in order (lock1 then lock2)")
        with self.lock1:
            with self.lock2:
                print("Worker 1: Got both locks safely!")
                time.sleep(0.1)
    
    def worker2_deadlock_free(self):
        """Worker with consistent lock ordering"""
        print("Worker 2: Acquiring locks in order (lock1 then lock2)")
        with self.lock1:
            with self.lock2:
                print("Worker 2: Got both locks safely!")
                time.sleep(0.1)

# =============================================================================
# 2. MEMORY MANAGEMENT CONCEPTS (GENERAL)
# =============================================================================

print("\n" + "=" * 60)
print("2. MEMORY MANAGEMENT CONCEPTS")
print("=" * 60)

class MemoryLayoutDemo:
    """Demonstrate different memory concepts"""
    
    def stack_vs_heap_explanation(self):
        """Explain stack vs heap memory"""
        
        # Stack memory: local variables, function calls
        def recursive_function(n, depth=0):
            if depth > 3:  # Limit recursion for demo
                return n
            
            # These variables are on the stack
            local_var = n * 2
            another_var = "stack variable"
            
            print(f"Depth {depth}: local_var = {local_var} (on stack)")
            return recursive_function(local_var, depth + 1)
        
        # Heap memory: dynamic allocation, objects
        # In Python, most objects are on the heap
        heap_list = [1, 2, 3, 4, 5]  # List object on heap
        heap_dict = {"key": "value"}  # Dict object on heap
        
        print("Stack demonstration:")
        result = recursive_function(5)
        
        print(f"\nHeap objects:")
        print(f"List ID: {id(heap_list)} (heap memory)")
        print(f"Dict ID: {id(heap_dict)} (heap memory)")
    
    def memory_fragmentation_demo(self):
        """Demonstrate memory fragmentation concepts"""
        
        # Simulate memory allocation patterns
        class MemoryBlock:
            def __init__(self, size, data):
                self.size = size
                self.data = data
        
        # Good allocation pattern - similar sizes
        good_blocks = [MemoryBlock(100, f"data_{i}") for i in range(10)]
        
        # Bad allocation pattern - varying sizes
        bad_sizes = [50, 200, 75, 300, 25, 400, 100, 150]
        bad_blocks = [MemoryBlock(size, f"data_{i}") 
                     for i, size in enumerate(bad_sizes)]
        
        print("Memory allocation patterns:")
        print(f"Good pattern (uniform): {len(good_blocks)} blocks of size 100")
        print(f"Bad pattern (varying): {len(bad_blocks)} blocks of varying sizes")

# =============================================================================
# 3. CACHING STRATEGIES
# =============================================================================

print("\n" + "=" * 60)
print("3. CACHING STRATEGIES")
print("=" * 60)

class LRUCache:
    """Least Recently Used cache implementation"""
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.usage_order = deque()
    
    def get(self, key: str) -> Optional[any]:
        if key in self.cache:
            # Move to end (most recently used)
            self.usage_order.remove(key)
            self.usage_order.append(key)
            return self.cache[key]
        return None
    
    def put(self, key: str, value: any) -> None:
        if key in self.cache:
            # Update existing key
            self.cache[key] = value
            self.usage_order.remove(key)
            self.usage_order.append(key)
        else:
            # Add new key
            if len(self.cache) >= self.capacity:
                # Remove least recently used
                lru_key = self.usage_order.popleft()
                del self.cache[lru_key]
            
            self.cache[key] = value
            self.usage_order.append(key)
    
    def display_state(self):
        print(f"Cache: {self.cache}")
        print(f"Usage order: {list(self.usage_order)}")

class CacheStrategies:
    """Different caching strategies and their trade-offs"""
    
    def __init__(self):
        self.cache_hits = 0
        self.cache_misses = 0
        self.write_through_cache = {}
        self.write_back_cache = {}
        self.dirty_flags = set()
    
    def write_through(self, key: str, value: any):
        """Write-through caching: write to cache and storage simultaneously"""
        # Write to cache
        self.write_through_cache[key] = value
        
        # Write to persistent storage (simulated)
        self._write_to_storage(key, value)
        
        print(f"Write-through: {key} = {value} (written to both cache and storage)")
    
    def write_back(self, key: str, value: any):
        """Write-back caching: write to cache first, storage later"""
        # Write to cache
        self.write_back_cache[key] = value
        
        # Mark as dirty (needs to be written to storage)
        self.dirty_flags.add(key)
        
        print(f"Write-back: {key} = {value} (written to cache, marked dirty)")
    
    def flush_dirty_data(self):
        """Flush dirty data from write-back cache to storage"""
        for key in self.dirty_flags:
            if key in self.write_back_cache:
                self._write_to_storage(key, self.write_back_cache[key])
                print(f"Flushed {key} to storage")
        
        self.dirty_flags.clear()
    
    def _write_to_storage(self, key: str, value: any):
        """Simulate writing to persistent storage"""
        time.sleep(0.01)  # Simulate storage latency

# =============================================================================
# 4. DATABASE CONCEPTS
# =============================================================================

print("\n" + "=" * 60)
print("4. DATABASE CONCEPTS")
print("=" * 60)

class DatabaseConcepts:
    """Demonstrate fundamental database concepts"""
    
    def __init__(self):
        self.data = {}
        self.indexes = defaultdict(dict)
        self.transaction_log = []
    
    def explain_acid_properties(self):
        """Explain ACID properties with examples"""
        
        print("ACID Properties:")
        print("1. Atomicity: All operations in a transaction succeed or all fail")
        print("2. Consistency: Database remains in valid state after transaction")
        print("3. Isolation: Concurrent transactions don't interfere")
        print("4. Durability: Committed changes survive system failures")
        
        # Simulate a transaction that demonstrates atomicity
        try:
            self.begin_transaction()
            self.insert("user_1", {"name": "Alice", "balance": 1