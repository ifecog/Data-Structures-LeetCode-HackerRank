"""
    Given the head of a singly linked list and two integers left and right where left <= right, reverse the nodes of the list from position left to position right, and return the reversed list.

    Args:
        left (int): Left pointer
        right (int): Right pinter
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
def create_linked_list(values):
    dummy = ListNode(0)
    curr = dummy
    for val in values:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next
        
def print_linked_list(head):
    current = head
    while current:
        print(current.val, end=" ")
        current = current.next
    print()


def reverse_between(head, left, right):
    if not head or left == right:
        return head
    
    dummy = ListNode(0, head)
    prev = dummy
    
    # Move prev to the node before left
    for _ in range(left - 1):
        prev = prev.next
    
    # Reverse the sublist
    curr = prev.next
    prev_sublist = None
    for _ in range(right - left + 1):
        nxt = curr.next
        curr.next = prev_sublist
        prev_sublist = curr
        curr = nxt
        
    # Reconnect the reversed sublist
    prev.next.next = curr
    prev.next = prev_sublist
    
    return dummy.next
        
        
# Test case
head = create_linked_list([1, 2, 3, 4, 5])
left, right = 2, 4
new_head = reverse_between(head, left, right)
print_linked_list(new_head)