"""You are given an array of words where each word consists of lowercase English letters.

wordA is a predecessor of wordB if and only if we can insert exactly one letter anywhere in wordA without changing the order of the other characters to make it equal to wordB.

For example, "abc" is a predecessor of "abac", while "cba" is not a predecessor of "bcad".
A word chain is a sequence of words [word1, word2, ..., wordk] with k >= 1, where word1 is a predecessor of word2, word2 is a predecessor of word3, and so on. A single word is trivially a word chain with k == 1.

Return the length of the longest possible word chain with words chosen from the given list of words."""

# Instead of building from one word, we can check the next word and see if we can remove a character from it and get the previous word (in the correct order).
# dp[word] is the length of the longest possible word chain ending at word

def longestStrChain(words):
    # Sort words by length
    words.sort(key=len)
    print(words)
    
    dp = {} # dp[word] = longest chain ending at word
    max_chain = 1
    
    for word in words:
        dp[word] = 1
        
        # Try removing one character at every position
        for i in range(len(word)):
            prev = word[:i] + word[i+1:]
            
            if prev in dp:
                dp[word] = max(dp[word], dp[prev] + 1)
        
        max_chain = max(max_chain, dp[word])
    
    return max_chain

words = ["xbc","pcxbcf","xb","cxbc","pcxbc"]
print(longestStrChain(words))