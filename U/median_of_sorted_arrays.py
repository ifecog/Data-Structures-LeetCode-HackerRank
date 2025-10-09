"""Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays.
    The overall runtime complexity should be 0(log(m+n))

    Args:
        nums1 (array): an array of integers
        nums2 (array): an array of integers
"""

# def arrayMedian(nums1, nums2):   
#     # Define a nested function to merge the arrays
#     def merge_arrays(arr1, arr2):
#         # Ensure that arr1 has the capacity hold all the elements in the combination of both arrays
#         # This is done by extending arr1 with 0s to match the length of the combined array
#         arr1 += [0] * len(arr2)
        
#         # Initialize pointers
#         p1, p2, p_merged = len(arr1) - len(arr2) - 1, len(arr2) - 1, len(arr1) - 1
        
#         while p1 >= 0 and p2 >= 0:
#             if arr1[p1] >= arr2[p2]:
#                 arr1[p_merged] = arr1[p1]
#                 p1 -= 1
#             else:
#                 arr1[p_merged] = arr2[p2]
#                 p2 -= 1
#             p_merged -= 1
            
#         if p2 >= 0:
#             arr1[:p2 + 1] = arr2[:p2 + 1]
        
#         return arr1
    
#     # Implement the merge_arrays function to merge nums1 and nums2
#     nums = merge_arrays(nums1, nums2)
#     print('Merged Array:', nums)
#     n = len(nums)
    
#     if n % 2 == 0:
#         return (nums[(n // 2) - 1] + nums[n // 2]) / 2
#     else:
#         return nums[n // 2]


def findMedianSortedArrays(nums1, nums2):
    # Always binary search on the smaller array for efficiency
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1  

    m, n = len(nums1), len(nums2)
    total = m + n
    half = total // 2  # target number of elements in left partition

    left, right = 0, m
    while left <= right:
        i = (left + right) // 2   # partition index in nums1
        j = half - i              # partition index in nums2

        # Elements just before and after each partition
        left1 = nums1[i - 1] if i > 0 else float('-inf')
        right1 = nums1[i] if i < m else float('inf')
        left2 = nums2[j - 1] if j > 0 else float('-inf')
        right2 = nums2[j] if j < n else float('inf')

        # ✅ Correct partition found:
        # left halves of both arrays ≤ right halves of both arrays
        if left1 <= right2 and left2 <= right1:
            # Odd total → median is the first element in right half
            if total % 2 == 1:
                return min(right1, right2)
            # Even total → median is average of two middle values
            return (max(left1, left2) + min(right1, right2)) / 2
        
        # ❌ Too far right in nums1 → move left
        elif left1 > right2:
            right = i - 1
        # ❌ Too far left in nums1 → move right
        else:
            left = i + 1

    
# Example usage:
nums1 = [1, 2, 6, 9]
nums2 = [3, 4, 7, 8, 9, 10]
result = findMedianSortedArrays(nums1, nums2)
print('Median:', result) 