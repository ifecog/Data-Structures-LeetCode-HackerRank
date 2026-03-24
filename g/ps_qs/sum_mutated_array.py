"""Given an integer array arr and a target value target, return the integer value such that when we change all the integers larger than value in the given array to be equal to value, the sum of the array gets as close as possible (in absolute difference) to target.

In case of a tie, return the minimum such integer.

Notice that the answer is not neccesarilly a number from arr."""

def findBestValue(arr: list[int], target: int) -> int:
    # Binary search from 0 to max of arr
    left, right = 0, max(arr)
    
    def calculate_sum(threshold):
        """Calculates the sum of the array when capped at threeshold"""
        return sum(min(num, threshold) for num in arr)
    
    # Find the lower bound where sum is closest to target
    while left < right:
        mid = (left + right) // 2
        if calculate_sum(mid) < target:
            left = mid + 1
        else:
            right = mid
            
    # Check 'left' and 'left-1' because the closest value could be slightly below or slightly above the target
    sum_at_left = calculate_sum(left)
    sum_at_prev = calculate_sum(left - 1)
    
    if abs(sum_at_left - target) < abs(sum_at_prev - target):
        return left
    else:
        return left - 1
    

arr = [4, 9, 3]
target = 10
print(findBestValue(arr, target))


"""There is a fixed size array of integers. And we are given a number S. We need to pick a number x from integers (doesn't have to be in the array) and truncate each array integer to largest optimal number such that sum of array after truncations is storage limit S."""

def maxTruncationValue(arr, S):
    left, right = 0, max(arr)
    
    def calc_sum(threshold):
        return sum(min(num, threshold) for num in arr)
    
    while left <= right:
        mid = (left + right) // 2
        
        if calc_sum(mid) <= S:
            best = mid
            left = mid + 1
        else:
            right = mid - 1
    return best

arr = [2, 4, 6, 8]
S = 13
print(maxTruncationValue(arr, S))