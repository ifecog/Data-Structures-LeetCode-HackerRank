"""You are given an array of k linked-lists lists, each linked-list is sorted in ascending order.

Merge all the linked-lists into one sorted linked-list and return it.
"""
import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
def mergeKLists(lists):
    heap = []
    
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
            
    # Create a dummy node to build the result list
    dummy = ListNode(0)
    current = dummy
    
    # Process the heap until it is empty
    while heap:
        val, idx, node = heapq.heappop(heap)
        
        # Append the smallest node to the merged list
        current.next = node
        current = current.next
        
        # If there is a node in the same list, push it into the heap
        if node.next:
            heapq.heappush(heap, (node.next.val, idx, node.next))
            
    # Return the merged linked list starting from dummy.next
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