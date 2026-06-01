"""Given an integer array nums and two integers lower and upper, return the number of range sums that lie in [lower, upper] inclusive.

Range sum S(i, j) is defined as the sum of the elements in nums between indices i and j inclusive, where i <= j."""

def countRangeSum(nums, lower, upper):
    n = len(nums)
    
    # Build prefix sum array
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
        
    # Divide and Conquer
    def sort_and_count(lo, hi):
        if hi - lo <= 1:
            return 0
        
        mid = (hi + lo) // 2
        
        # Count in left + right
        count = sort_and_count(lo, mid) + sort_and_count(mid, hi)
        
        # Count cross pairs
        j = k = mid
        
        for left in prefix[lo:mid]:
            # Move k until >= lower
            while k < hi and prefix[k] - left < lower:
                k += 1
            
            # Move j until > upper
            while j < hi and prefix[j] - left <= upper:
                j += 1
                
            count += j - k
        
        # Merge sort
        prefix[lo:hi] = sorted(prefix[lo:hi])
        
        return count
    
    return sort_and_count(0, len(prefix))
        
    # def merge_sort(arr):
    #     if len(arr) <= 1:
    #         return 0
        
    #     mid = len(arr) // 2
    #     left = arr[:mid]
    #     right = arr[mid:]


# def countRangeSum(nums, lower, upper):
#     n = len(nums)
#     count = 0
    
#     for i in range(n):
#         curr_sum = 0
#         for j in range(i, n):
#             curr_sum += nums[j]
#             if lower <= curr_sum <= upper:
#                 count += 1
    
#     return count


nums = [-2,5,-1]
lower = -2
upper = 2
print(countRangeSum(nums, lower, upper))