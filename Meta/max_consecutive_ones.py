"""Given a binary array, find the maximum number of consecutive 1s in this array if you can flip at most one 0. """


def findMaxConsecutiveOnes(nums):
    left = 0
    zeros = 0
    max_len = 0

    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1

        # shrink window if more than one zero
        while zeros > 1:
            if nums[left] == 0:
                zeros -= 1
            left += 1

        # window [left, right] is valid with at most 1 zero
        max_len = max(max_len, right - left + 1)

    return max_len
 
input = [1, 0, 1, 1, 0]
print(findMaxConsecutiveOnes(input))


def maxConsecutive(nums):
    count = max_count = 0
    for num in nums:
        if num == 1:
            count += 1
            if count > max_count:
                max_count = count
        else:
            count = 0
    return max_count

nums = [1,1,0,1,1,1]
print((maxConsecutive(nums)))