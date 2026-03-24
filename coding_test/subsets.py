"""Given an integer array nums of unique elements, return all possible subsets (the power set).

The solution set must not contain duplicate subsets. Return the solution in any order."""


def subsets(nums):
    res = []
    
    def backtrack(start, path):
        res.append(path[:])
        
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(0, [])
    return res

"""Given an integer array nums that may contain duplicates, return all possible (the power set). The solution set must not contain duplicate subsets. Return the solution in any order."""

def suubsetsII(nums):
    nums.sort()
    res = []
    
    def backtrack(start, path):
        res.append(path[:])
        
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return res



nums = [1,2,3]
print(subsets(nums))

nums1 = [1,2,2]
print(suubsetsII(nums1))