"""Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a space-separated sequence of one or more dictionary words.

Note that the same word in the dictionary may be reused multiple times in the segmentation.


dp[i] means: Can s[0:i] be segmented using words from the dictionary?

dp[0] = True (empty string is segmentable)
"""

def wordBreak(s, wordDict):
    word_set = set(wordDict)
    n = len(s)
    dp = [False] * (n + 1)
    print(dp)
    dp[0] = True # Empty string is valid
    
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    print(dp)
    return dp[n]


# Example usage
s = "applepenapple"
wordDict = ["apple", "pen"]
print(wordBreak(s, wordDict))