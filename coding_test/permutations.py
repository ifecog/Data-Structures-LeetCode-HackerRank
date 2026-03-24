"""Given an array nums of distinct integers, return all the possible permutations. You can return the answer in any order."""

def permuteUnique(nums):
    nums.sort()
    n = len(nums)
    res = []
    
    def backtrack(path, used):
        if len(path) == n:
            res.append(path[:])
            return
        
        for i in range(n):
            if used[i]:
                continue
            if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                continue
            
            used[i] = True
            path.append(nums[i])
            
            backtrack(path, used)
            path.pop()
            used[i] = False
                
    
    backtrack([], [False] * n)
    
    return res

nums = [1, 1, 2]
print(permuteUnique(nums))



def permute(nums):
    res = []
    n = len(nums)
    
    def backtrack(path, used):
        # Base case: if the current permutation has all the elements, store a copy.
        if len(path) == n:
            res.append(path[:])
            return
        
        for i in range(n):
            if not used[i]:
                used[i] = True
                path.append(nums[i])
                
                backtrack(path, used)
                path.pop()
                used[i] = False
    
    backtrack([], [False] * n)
    return res

nums = [1, 2, 3]
print(permute(nums))
