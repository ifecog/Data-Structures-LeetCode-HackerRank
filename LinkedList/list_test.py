import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
# Helper tp build a linked list from a list
def build_linked_list(values):
    dummy = ListNode(0)
    current = dummy
    for v in values:
        current.next = ListNode(v)
        current = current.next
    return dummy.next

# Helper to print a linked list
def print_linked_list(head):
    while head:
        print(head.val, end=' -> ' if head.next else '')
        head = head.next
    print()
        
def mergeKLists(lists):
    heap = []
    for i, node in enumerate(lists):
        heapq.heappush(heap, (node.val, i, node))
        
    dummy = ListNode(0)
    current = dummy
    
    while heap:
        val, idx, node = heapq.heappop(heap)
        
        current.next = node
        current = current.next
        
        if node.next:
            heapq.heappush(heap, (node.next.val, idx, node.next))
            
    return dummy.next


