"""Alice has some number of cards and she wants to rearrange the cards into groups so that each group is of size groupSize, and consists of groupSize consecutive cards.

Given an integer array hand where hand[i] is the value written on the ith card and an integer groupSize, return true if she can rearrange the cards, or false otherwise."""

from collections import Counter

def isNStraightHand(hand, groupSize):
    if len(hand) % groupSize != 0:
        return False
    
    count = Counter(hand)
    # print(count.items())
    
    for num in sorted(count):
        if count[num] > 0:
            freq = count[num]
            
            # Try to build 'freq' groups starting from num
            for next_num in range(num, num + groupSize):
                if count[next_num] < freq:
                    return False
                count[next_num] -= freq
    
    return True


hand = [1,2,3,6,2,3,4,7,8]
groupSize = 3
print(isNStraightHand(hand, groupSize))


"""You are given a list of items grouped into sections, each of equal size. The first input is a 2D array where each sub-array represents a section with the item numbers. For example, {{2, 2, 6}, {1, 3, 4}, {2, 3, 4}}.
You need to reorganize the items such that each section has the item numbers in ascending order, with no repeated item numbers within a section. The structure must be preserved, meaning the number of sections and the number of items per section should remain unchanged."""

def reorganize(sections):
    m, n = len(sections), len(sections[0])
    
    nums = [num for row in sections for num in row]
    nums.sort()
    
    freq = Counter(nums)
    if max(freq.values()) > m:
        return None
        
    res = [[0] * n for _ in range(m)]
    i = 0
    
    # Fill column by column
    for c in range(n):
        for r in range(m):
            res[r][c] = nums[i]
            i += 1
    
    return res


sections = [[2, 2, 6], [1, 3, 4], [2, 3, 4]]
print(reorganize(sections))