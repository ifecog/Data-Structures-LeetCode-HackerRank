"""You are given two non-empty linked lists representing two non-negative integers. The most significant digit comes first and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list.

You may assume the two numbers do not contain any leading zero, except the number 0 itself."""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        

def addTwoNumbers(l1, l2):
    s1, s2 = [], []
    
    # Push values into the stack
    while l1:
        s1.append(l1.val)
        l1 = l1.next
    
    while l2:
        s2.append(l2.val)
        l2 = l2.next
        
    carry = 0
    head = None # result list built from front
    
    # Process digits from least significant
    while s1 or s2 or carry:
        val1 = s1.pop() if s1 else 0
        val2 = s2.pop() if s2 else 0
        
        total = val1 + val2 + carry
        digit = total % 10
        carry = total // 10
        
        # Insert node at the front
        node = ListNode(digit)
        node.next = head
        head = node
        
    return head

# Helper function to create a linked list from a list
def create_linked_list(lst):
    dummy = ListNode()
    current = dummy
    for val in lst:
        current.next = ListNode(val)
        current = current.next
    return dummy.next

# Helper function to print linked list
def print_linked_list(node):
    while node:
        print(node.val, end=" -> " if node.next else "\n")
        node = node.next
        

l1 = [7,2,4,3]
l2 = [5,6,4]
l1_list = create_linked_list(l1)
l2_list = create_linked_list(l2)

sol = addTwoNumbers(l1_list, l2_list)
print_linked_list(sol)