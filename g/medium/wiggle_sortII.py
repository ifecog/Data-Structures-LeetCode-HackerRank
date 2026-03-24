"""Given an integer array nums, reorder it such that nums[0] < nums[1] > nums[2] < nums[3]....

You may assume the input array always has a valid answer."""

def wiggleSortII(nums: list[int]):
    n = len(nums)
    nums.sort()

    # Split into 2 halves
    mid = (n + 1) // 2
    small = nums[:mid][::-1] # reverse smaller half
    large = nums[mid:][::-1] # reverse larger half

    # Fill nums in wiggle pattern
    nums[::2] = small
    nums[1::2] = large 
    

nums = [1,5,1,1,6,4]
print(wiggleSortII(nums))

# nums = [1,1,1,4,5,6]
# small = [1,1,1], large = [6,5,4]
    

class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        n = len(nums)
        nums.sort()
        mid = (n - 1) // 2
        nums[::2], nums[1::2] = nums[mid::-1], nums[:mid:-1]