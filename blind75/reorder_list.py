"""You are given the head of a singly linked-list. The list can be represented as:

L0 → L1 → … → Ln - 1 → Ln

Reorder the list to be on the following form:

L0 → Ln → L1 → Ln - 1 → L2 → Ln - 2 → …

You may not modify the values in the list's nodes. Only nodes themselves may be changed."""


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
    
def reorderList(head):
    if not head or not head.next:
        return

    # Find the middle of the linked list
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    # Reverse the second half of the list
    prev, curr = None, slow.next
    slow.next = None # to disconnect the second half of the list
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    first, second = head, prev
    while second:
        tmp1, tmp2 = first.next, second.next

        first.next = second
        second.next = tmp1

        first = tmp1
        second = tmp2

    return head

# Example usage
head = [1,2,3,4]
list_head = create_linked_list(head)
ans = reorderList(list_head)
print_linked_list(ans)  


















        