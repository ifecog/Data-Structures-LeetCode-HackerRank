"""Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets."""

def threeSum(nums):
    nums.sort()
    n = len(nums)
    result = []
    
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        left, right = i + 1, n - 1
        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]
            
            if current_sum == 0:
                result.append([nums[i], nums[left], nums[right]])
                
                # Move past duplicates on the left
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                # Move past duplicates on the right
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                    
                # Move both pointers after storing the triplet
                left += 1
                right -= 1
                
            elif current_sum < 0:
                left += 1
            
            else:
                right -= 1
                
    return result


# Example usage
print(threeSum([-1, 0, 1, 2, -1, -4]))

# def three_sum(nums, target):
#     nums.sort()
#     n = len(nums)
    
#     for i in range(n - 2):
#         if i > 0 and nums[i] == nums[i - 1]:
#             continue
        
#         left, right = i + 1, n - 1
        
#         while left < right:
#             current_sum = nums[i] + nums[left] + nums[right]
            
#             if current_sum == target:
#                 return [i, left, right]
            
#             elif current_sum < target:
#                 left += 1
            
#             else:
#                 right -= 1
    
#     return []

# # Example usage
# nums = [12, 3, 4, 1, 6, 9]
# target = 24
# print(three_sum(nums, target))