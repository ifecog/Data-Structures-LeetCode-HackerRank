class ListNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None


def plusOne(head: ListNode) -> ListNode:
    dummy = ListNode(0)
    print(dummy.val)
    dummy.next = head
    
    # Find rightmost non-9 digit
    non_nine = dummy
    curr = head
    
    while curr:
        if curr.val != 9:
            non_nine = curr
        curr = curr.next
        
    # Increment non-nine digit
    non_nine.val += 1
    
    # Set all following digits to 0
    curr = non_nine.next
    while curr:
        curr.val = 0
        curr = curr.next
    
    return dummy if dummy.val == 1 else dummy.next


# Example usage
def create_linked_list(lst):
    dummy = ListNode(0)
    current = dummy
    for val in lst:
        current.next = ListNode(val)
        current = current.next
    return dummy.next

def print_linked_list(node):
    while node:
        print(node.val, end=' -> ' if node.next else '\n')
        node = node.next

# Example: 129 + 1 = 130
head = create_linked_list([3, 2, 3])
result = plusOne(head)
print_linked_list(result)  # 1 -> 3 -> 0