class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        

def merge_lists(list1, list2):
    dummy = ListNode(0)
    current = dummy
    
    while list1 and list2:
        if list1.val < list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next
        
        current = current.next
    
    current.next = list1 if list1 is not None else list2
    
    return dummy.next


def create_linked_list(lst):
    dummy = ListNode()
    current = dummy
    for val in lst:
        current.next = ListNode(val)
        current = current.next
    return dummy.next

def print_linked_list(node):
    while node:
        print(node.val, end=' -> ' if node.next else '\n')
        node = node.next
        
        
# Create two sorted linked lists
list1 = create_linked_list([1, 3, 5])
list2 = create_linked_list([2, 4, 6])

# Merge the two lists
merged = merge_lists(list1, list2)

# Print the result
print("Merged Linked List:")
print_linked_list(merged)
