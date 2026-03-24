"""Given the head of a singly linked list, return true if it is a palindrome or false otherwise."""

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
def reorderList(head: Optional[ListNode]):
    if not head or not head.next:
        return True
    
    res = []
    while head:
        res.append(head.val)
        head = head.next
    
    return res == res[::-1]
    
    # slow, fast = head, head
    # while fast and fast.next:
    #     slow = slow.next
    #     fast = fast.next.next
    
    # prev = None
    # while slow:
    #     nxt = slow.next
    #     slow.next = prev
    #     prev = slow
    #     slow = nxt
    
    # left, right = head, prev
    # while right:
    #     if left.val != right.val:
    #         return False
    #     left = left.next
    #     right = right.next
    
    # return True
    