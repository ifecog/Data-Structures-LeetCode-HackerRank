"""You are given an array of k linked-lists lists, each linked-list is sorted in ascending order.

Merge all the linked-lists into one sorted linked-list and return it.
"""
import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        

def mergeKLists(lists):   
    # Create a dummy head for the merged result list
    dummy = ListNode(0)
    curr = dummy  # Pointer to build the merged list
    
    # Min-heap to always get the smallest node from all lists
    heap = []
    
    # Initialize heap with the first node from each non-empty list
    for i, node in enumerate(lists):
        if node:  # Only add if list is not empty
            # Push (value, index, node) tuple to heap
            # i (index) ensures uniqueness for tie-breaking when values are equal
            heapq.heappush(heap, (node.val, i, node))
            
    # Process until heap is empty (all lists exhausted)
    while heap:
        # Pop the smallest node from the heap
        val, idx, node = heapq.heappop(heap)
        
        # Add this node to the merged list
        curr.next = node
        curr = curr.next  # Move pointer forward
        
        # If this node has a next node in its original list,
        # push that next node to the heap for consideration
        if node.next:
            heapq.heappush(heap, (node.next.val, idx, node.next))
        
    # Return the merged list (skip dummy head)
    return dummy.next

#  Helper to build a linked list from a list
def build_linked_list(values):
    dummy = ListNode(0)
    current = dummy
    for v in values:
        current.next = ListNode(v)
        current = current.next
    return dummy.next

# Helper to print a linked list
def print_linked_list(head):
    while head:
        print(head.val, end=' -> ' if head.next else '')
        head = head.next
    print()

# 👇 Example input: 3 sorted linked lists
list1 = build_linked_list([1, 4, 5])
list2 = build_linked_list([1, 3, 4])
list3 = build_linked_list([2, 6])

lists = [list1, list2, list3]

# Call the function
merged = mergeKLists(lists)

# Print the merged result
print_linked_list(merged)