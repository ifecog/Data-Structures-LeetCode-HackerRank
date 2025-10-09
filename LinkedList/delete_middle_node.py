class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
def print_linked_list(node):
    while node:
        print(node.val, end=' ' if node.next else '\n')
        node = node.next
    

def create_linked_list(lst):
    dummy = ListNode()
    current = dummy
    for val in lst:
        current.next = ListNode(val)
        current = current.next
    return dummy.next
    
    
def delete_middle(head):
    if not head or not head.next:
        return None
    
    prev = None
    slow, fast = head, head
    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next
    
    # Delete middle node
    prev.next = slow.next
    
    return head

# Test Case 1: Delete middle node from a list with odd length
head1 = create_linked_list([1, 2, 3, 4, 5])
new_head1 = delete_middle(head1)
print_linked_list(new_head1)