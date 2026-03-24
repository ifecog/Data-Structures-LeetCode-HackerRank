"""'Word Break with Constraints'
Given a string s and a dictionary of strings wordDict, determine if s can be segmented into a space-separated sequence of one or more dictionary words.
However, there's a twist: Each word in the dictionary can be used at most twice in the segmentation.
Return true if s can be segmented under this constraint, false otherwise.
Example 1:
plain
Copy

Input: s = "leetcode", wordDict = ["leet","code"]
Output: true
Explanation: "leet" + "code" = "leetcode". Each used once."""

from functools import lru_cache


def wordBreak(s: str, wordDict: list[str]) -> bool:
    word_set = set(wordDict)
    n = len(s)
    # count_tuples: (index, count)
    
    @lru_cache(None)
    def dfs(i, counts_tuple):
        if i == n:
            return True
                
        counts = dict(counts_tuple)
        
        for word in word_set:
            if s.startswith(word, i):
                if counts.get(word, 0) < 2:
                    new_counts = counts.copy()
                    new_counts[word] = new_counts.get(word, 0) + 1
                    
                    state = tuple(sorted(new_counts.items()))
                    if dfs(i + len(word), state):
                        return True
        
        return False
    
    return dfs(0, tuple())

s = "leetcode"
wordDict = ["leet", "code"]
print(wordBreak(s, wordDict))

a = (('a', 1),)
check = dict(a)
print(check)