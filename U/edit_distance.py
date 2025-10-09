"""Given two strings word1 and word2, return the minimum number of operations required to convert word1 to word2.

You have the following three operations permitted on a word:

    Insert a character
    Delete a character
    Replace a character
    
    
dp[i][j] represents the minimum number of operations required to convert the first i characters of word1 to the first j characters of word2.
"""

def minDistance(word1, word2):
    m, n = len(word1), len(word2)
    
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Base case 1: Converting word1 to an empty word2 requires deleting all characters of word1
    for i in range(m + 1):
        dp[i][0] = i # delete all chars from word1
    
    # Base case 2: Converting an empty word1 to word2 requires inserting all characters of word2
    for j in range(n + 1):
        dp[0][j] = j # insert all chars into word1
        
    # Fill the dp table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1] # chars match, no new operation
            else:
                dp[i][j] = 1 + min(
                    dp[i-1][j], # delete from word 1
                    dp[i][j-1], # insert into word 1
                    dp[i-1][j-1] # replace char
                )
    return dp[m][n]


