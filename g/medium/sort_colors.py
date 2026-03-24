"""Given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function.
"""

def sortColors(nums: list[int]):
    low = 0 # boundary for next 0
    mid = 0 # current index
    high = len(nums) - 1 # boundary for next 2
    
    while mid <= high:
        if nums[mid] == 0:
            # Put 0 into the left (red) region
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        
        elif nums[mid] == 1:
            # 1 is already in the correct middle region
            mid += 1
        
        else:
            # Put 2 into the right region
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1