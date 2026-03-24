"""Given the head of a linked list, remove the nth node from the end of the list and return its head."""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
def removeNthFromEnd(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    
    # Move fast pointer n+1 steps ahead so slow will land before the target node when fast hits end
    for _ in range(n + 1):
        fast = fast.next
    
    # Move both pointers until fast reaches the end
    while fast:
        slow = slow.next
        fast = fast.next
        
    # Now, slow.next is the node we must remove
    slow.next = slow.next.next
    
    return dummy.next

        
def create_linked_list(lst):
    dummy = ListNode()
    curr = dummy
    for l in lst:
        curr.next = ListNode(l)
        curr = curr.next    
    return dummy.next

def print_linked_list(node):
    while node:
        print(node.val, end=' -> ' if node.next else '/n')
        node = node.next