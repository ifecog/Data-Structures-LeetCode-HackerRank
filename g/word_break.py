"""Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a space-separated sequence of one or more dictionary words.

Note that the same word in the dictionary may be reused multiple times in the segmentation."""

def wordBreak(s: str, wordDict: list[str]) -> bool:
    # dp[i] is true if word s[:i] can be sesgmented into a space-separated sequence of one ot more words in wordDict
    n = len(s)
    word_set = set(wordDict)
    
    dp = [False] * (n + 1)
    dp[0] = True

    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    return dp[n]

s = "leetcode"
wordDict = ["leet","code"]
print(wordBreak(s, wordDict))


"""Given a string s and a dictionary of strings wordDict, add spaces in s to construct a sentence where each word is a valid dictionary word. Return all such possible sentences in any order.

Note that the same word in the dictionary may be reused multiple times in the segmentation."""

def wordBreak(s: str, wordDict: list[str]) -> list[str]:
    # Convert wordDict to set for O(1) lookup
    word_set = set(wordDict)
    n = len(s)
    memo = {}
    
    def dfs(start):
        # Base case: reached the end of string, return empty string to build upon
        if start == n:
            return ['']
        
        # Return memoized result if we've already computed sentences from this position
        if start in memo:
            return memo[start]
        
        # List to store all valid sentences starting from current position
        sentences = []
        
        # Try all possible words starting from current position
        for end in range(start + 1, n + 1):
            word = s[start:end]
            
            # If current substring is a valid word in dictionary
            if word in word_set:
                # Recursively get all valid sentences for the remaining substring
                rest_sentence = dfs(end)
                
                # Combine current word with each valid sentence from the rest
                for rest in rest_sentence:
                    # If rest is empty (we're at the end), just use the word
                    # Otherwise, add a space between word and rest
                    sentence = word if rest == '' else word + ' ' + rest
                    sentences.append(sentence)
        
        # Memoize the result for this starting position
        memo[start] = sentences
        
        return sentences    
    
    # Start DFS from position 0
    return dfs(0)

## Example Walkthrough

# For `s = "catsanddog"`, `wordDict = ["cat", "cats", "and", "sand", "dog"]`:
# ```
# dfs(0):
#   - word="cat" (valid) → dfs(3)
#     - word="sand" (valid) → dfs(7)
#       - word="dog" (valid) → dfs(10) → ['']
#       - returns ["dog"]
#     - returns ["sand dog"]
#   - word="cats" (valid) → dfs(4)
#     - word="and" (valid) → dfs(7)
#       - word="dog" (valid) → dfs(10) → ['']
#       - returns ["dog"]
#     - returns ["and dog"]
#   - returns ["cat sand dog", "cats and dog"]