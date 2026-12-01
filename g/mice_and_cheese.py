"""There are two mice and n different types of cheese, each type of cheese should be eaten by exactly one mouse.

A point of the cheese with index i (0-indexed) is:

reward1[i] if the first mouse eats it.
reward2[i] if the second mouse eats it.
You are given a positive integer array reward1, a positive integer array reward2, and a non-negative integer k.

Return the maximum points the mice can achieve if the first mouse eats exactly k types of cheese."""

def miceAndCheese(reward1, reward2, k):
    # Assume mouse 2 eats every cheese
    score = sum(reward2)
    
    # Profit if mouse 1 takes this cheese instead
    gains = []
    
    for r1, r2 in zip(reward1, reward2):
        gains.append(r1 - r2)
    
    # Take the k cheese that benefits mouse 1 the most
    gains.sort(reverse=True)
    print(gains)
    
    for i in range(k):
        score += gains[i]
    
    return score


reward1 = [1,1,3,4]
reward2 = [4,4,1,1]
k = 2
print(miceAndCheese(reward1, reward2, k))

# Check Two City Scheduling


"""1984. Minimum Difference Between Highest and Lowest of K Scores
You are given a 0-indexed integer array nums, where nums[i] represents the score of the ith student. You are also given an integer k.

Pick the scores of any k students from the array so that the difference between the highest and the lowest of the k scores is minimized.

Return the minimum possible difference."""

def minimumDifference(nums, k):
    if k == 1:
        return 0
    
    nums.sort()
    min_diff = float("inf")
    
    for i in range(len(nums) - k + 1):
        diff = nums[i + k - 1] - nums[i]
        min_diff = min(min_diff, diff)
    
    return min_diff

    
# nums = [9,4,1,7]
# k = 3
# print(minimumDifference(nums, k))

