"""Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays.
    The overall runtime complexity should be 0(log(m+n))

    Args:
        nums1 (array): an array of integers
        nums2 (array): an array of integers
"""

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