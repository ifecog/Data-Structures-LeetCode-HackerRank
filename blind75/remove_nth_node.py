"""Given the head of a linked list, remove the nth node from the end of the list and return its head."""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
def create_linked_list(values):
    dummy = ListNode(0)
    current = dummy
    for val in values:
        current.next = ListNode(val)
        current = current.next
    return dummy.next

def print_linked_list(node):
    while node:
        print(node.val, end=' -> ' if node.next else '\n')
        node = node.next
        

def removeNthFromEnd(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    
    for _ in range(n + 1):
        fast = fast.next
        
    # Move both pointers until fast hits the end
    while fast:
        fast = fast.next
        slow = slow.next
        
    # Skip the target node
    slow.next = slow.next.next
    
    return dummy.next