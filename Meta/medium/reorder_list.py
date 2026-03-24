"""You are given the head of a singly linked-list. The list can be represented as:

L0 → L1 → … → Ln - 1 → Ln

Reorder the list to be on the following form:

L0 → Ln → L1 → Ln - 1 → L2 → Ln - 2 → …

You may not modify the values in the list's nodes. Only nodes themselves may be changed."""
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def create_linked_list(llist):
    dummy = ListNode(0)
    current = dummy
    for ll in llist:
        current.next = ListNode(ll)
        current = current.next
    return dummy.next

def print_linked_list(node):
    while node:
        print(node.val, end=' -> ' if node.next else '\n')
        node = node.next
    
def reorderList(head: Optional[ListNode]):
    # Edge case: empty list or single node
    if not head or not head.next:
        return

    # 1️⃣ Find the middle of the linked list (slow-fast pointer)
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next           # moves 1 step
        fast = fast.next.next      # moves 2 steps

    # At this point, slow is at the middle

    # 2️⃣ Reverse the second half of the list
    prev, curr = None, slow.next
    slow.next = None               # split the list into two halves

    while curr:
        nxt = curr.next            # save next node
        curr.next = prev           # reverse pointer
        prev = curr                # move prev forward
        curr = nxt                 # move curr forward

    # prev is now the head of the reversed second half

    # 3️⃣ Merge the two halves alternately
    first, second = head, prev
    while second:
        tmp1, tmp2 = first.next, second.next  # save next pointers

        first.next = second       # link first → second
        second.next = tmp1        # link second → next of first

        first = tmp1              # move first pointer
        second = tmp2             # move second pointer

    return head


# Example usage
head = [1,2,3,4]
list_head = create_linked_list(head)
ans = reorderList(list_head)
print_linked_list(ans)  


















        