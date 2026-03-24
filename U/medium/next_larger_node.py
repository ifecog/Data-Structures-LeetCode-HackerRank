"""You are given the head of a linked list with n nodes.

For each node in the list, find the value of the next greater node. That is, for each node, find the value of the first node that is next to it and has a strictly larger value than it.

Return an integer array answer where answer[i] is the value of the next greater node of the ith node (1-indexed). If the ith node does not have a next greater node, set answer[i] = 0."""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
def create_linked_list(lst):
    dummy = ListNode()
    curr = dummy
    for el in lst:
        curr.next = ListNode(el)
        curr = curr.next
    return dummy.next

def print_linked_list(node):
    while node:
        print(node.val, end=" -> " if node.next else "\n")
        node = node.next

def nextLargerNodes(head: Optional[ListNode]):
    values = []
    curr = head
    
    while curr:
        values.append(curr.val)
        curr = curr.next
        
    ans = [0] * len(values)
    stack = [] # store indices
    
    for i, val in enumerate(values):
        while stack and val > values[stack[-1]]:
            idx = stack.pop()
            ans[idx] = val
        
        stack.append(i)
    
    return ans

head = [2,7,4,3,5]
llist = create_linked_list(head)
trya = nextLargerNodes(llist)
print(trya)