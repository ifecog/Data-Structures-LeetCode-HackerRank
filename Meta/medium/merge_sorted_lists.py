def merge(nums1, nums2):
    res = []
    i = j = 0
    
    while i < len(nums1) and j < len(nums2):
        # Get current values
        val1 = nums1[i] if i < len(nums1) else float('inf')
        val2 = nums2[j] if j < len(nums2) else float('inf')
        
        # Take smaller value
        if val1 <= val2:
            curr = val1
            i += 1
        else:
            curr = val2
            j += 1
        
        # Add if not duplicate
        if not res or res[-1] != curr:
            res.append(curr)
            
    # Handle remaining elements in nums1 and nums2
    while i < len(nums1):
        curr = nums1[i]
        i += 1
        if not res or res[-1] != curr:
            res.append(curr)
    
    while j < len(nums2):
        curr = nums2[j]
        j += 1
        if not res or res[-1] != curr:
            res.append(curr)
    
    return res


def merge3(nums1, nums2, nums3):
    merge2 = merge(nums1, nums2)
    merge_total = merge(merge2, nums3)
    return merge_total

# list1 = [1, 3, 5, 7]
# list2 = [2, 3, 4, 8]
# list3 = [3, 6, 7, 9]


# print(merge3(list1, list2, list3))

import heapq


def merge_k_lists(*lists):
    # heapq.merge returns an iterable of the merged values
    # We use a set or just check the last added to keep unique values
    merged_iterable = heapq.merge(*lists)
    # for val in merged_iterable:
    #     print(val, end='\n')
    # print(merged_iterable)
    
    res = []
    for val in merged_iterable:
        # Check for duplicates like in your original code
        if not res or res[-1] != val:
            res.append(val)
    return res

# Test
list1 = [1, 3, 5, 7]
list2 = [2, 3, 4, 8]
list3 = [3, 6, 7, 9]

print(merge_k_lists(list1, list2, list3)) 
# Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]