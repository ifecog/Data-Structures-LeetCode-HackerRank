"""Design your implementation of the circular queue. The circular queue is a linear data structure in which the operations are performed based on FIFO (First In First Out) principle, and the last position is connected back to the first position to make a circle. It is also called "Ring Buffer".

One of the benefits of the circular queue is that we can make use of the spaces in front of the queue. In a normal queue, once the queue becomes full, we cannot insert the next element even if there is a space in front of the queue. But using the circular queue, we can use the space to store new values.

Implement the MyCircularQueue class:

MyCircularQueue(k) Initializes the object with the size of the queue to be k.
int Front() Gets the front item from the queue. If the queue is empty, return -1.
int Rear() Gets the last item from the queue. If the queue is empty, return -1.
boolean enQueue(int value) Inserts an element into the circular queue. Return true if the operation is successful.
boolean deQueue() Deletes an element from the circular queue. Return true if the operation is successful.
boolean isEmpty() Checks whether the circular queue is empty or not.
boolean isFull() Checks whether the circular queue is full or not.
You must solve the problem without using the built-in queue data structure in your programming language. """

from threading import Lock, Condition

class MyCircularQueue:
    
    def __init__(self, k: int):
        self.capacity = k
        self.buffer = [0] * k
        self.front = 0
        self.size = 0
        
        self.lock = Lock()
        
        self.not_full = Condition(self.lock)
        self.not_empty = Condition(self.lock)
               
    def Front(self) -> int:
        if self.isEmpty():
            return -1        
        return self.buffer[self.front]
    
    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        
        rear = (self.front + self.size - 1) % self.capacity
        return self.buffer[rear]

    def enQueue(self, value: int) -> bool:
        with self.lock:
            if self.isFull():
                return False
            
            rear = (self.front + self.size) % self.capacity
            self.buffer[rear] = value
            self.size += 1
            return True
    
    def deQueue(self) -> bool:
        with self.lock:
            if self.isEmpty():
                return False
            
            self.front = (self.front + 1) % self.capacity
            self.size -= 1
            return True
    
    def isEmpty(self) -> bool:
        return self.size == 0
    
    def isFull(self) -> bool:
        return self.size == self.capacity
    
    
q = MyCircularQueue(3)

print(q.enQueue(1))   # True
print(q.enQueue(2))   # True
print(q.enQueue(3))   # True
print(q.enQueue(4))   # False (queue is full)

print(q.Rear())       # 3
print(q.isFull())     # True

print(q.deQueue())    # True (removes 1)

print(q.enQueue(4))   # True (wraps around)

print(q.Rear())       # 4
print(q.Front())      # 2

print(q.deQueue())    # True (removes 2)
print(q.deQueue())    # True (removes 3)

print(q.Front())      # 4
print(q.Rear())       # 4

print(q.deQueue())    # True (removes 4)

print(q.isEmpty())    # True
print(q.Front())      # -1
print(q.Rear())       # -1


        
    # def enQueue1(self, value: int) -> bool:
    #     with self.not_full:
            
    #         while self.isFull():
    #             self.not_full.wait()
            
    #         rear = (self.front + self.size) % self.capacity
    #         self.buffer[rear] = value
    #         self.size += 1
            
    #         self.not_empty.notify()
    
    # def deQueue1(self) -> bool:
    #     with self.not_empty:
            
    #         while self.isEmpty():
    #             self.not_empty.wait()
                
    #         self.front = (self.front + 1) % self.capacity
    #         self.size -= 1
            
    #         self.not_full.notify()