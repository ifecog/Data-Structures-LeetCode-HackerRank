"""Given the head of a linked list, reverse the nodes of the list k at a time, and return the modified list.

k is a positive integer and is less than or equal to the length of the linked list. If the number of nodes is not a multiple of k then left-out nodes, in the end, should remain as it is.

You may not alter the values in the list's nodes, only nodes themselves may be changed."""
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverseKGroup(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    # dummy node to simpplify handling of head reversals
    dummy = ListNode(0)
    dummy.next = head
    prev_group_end = dummy
    
    while True:
        # Check if there are at least k nodes left
        kth = prev_group_end
        for _ in range(k):
            kth = kth.next
            if not kth:
                return dummy.next
            
        # Reverse kth nodes
        group_start = prev_group_end.next
        next_group_start = kth.next
        
        prev = next_group_start
        curr = group_start
        
        # Reverse curruent group
        while curr != next_group_start:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
            
        # Connect reversed group
        prev_group_end.next = kth
        prev_group_end = group_start