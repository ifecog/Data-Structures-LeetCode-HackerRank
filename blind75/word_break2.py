"""Given a string s and a dictionary of strings wordDict, add spaces in s to construct a sentence where each word is a valid dictionary word. Return all such possible sentences in any order.

Note that the same word in the dictionary may be reused multiple times in the segmentation."""

def wordBreak(s, wordDict):
    n = len(s)
    word_set = set(wordDict)
    memo = {}
    
    def dfs(start):
        if start in memo:
            return memo[start]
        
        # If we reached the end, return list with empty string
        if start == len(s):
            return ['']
        
        sentences = []
        
        for end in range(start + 1, n + 1):
            word = s[start:end]
            
            if word in word_set:
                # Get all sentences from the rest of the string
                rest_sentences = dfs(end)
                
                for rest in rest_sentences:
                    # Avoid extra space at the end
                    sentence = word if rest == '' else word + ' ' + rest
                    sentences.append(sentence)
                    
        memo[start] = sentences
        return sentences
    
    return dfs(0)


s = "catsanddog"
wordDict = ["cat","cats","and","sand","dog"]
print(wordBreak(s, wordDict))