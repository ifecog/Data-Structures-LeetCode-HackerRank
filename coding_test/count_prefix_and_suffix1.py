"""You are given a 0-indexed string array words.

Let's define a boolean function isPrefixAndSuffix that takes two strings, str1 and str2:

    isPrefixAndSuffix(str1, str2) returns true if str1 is both a 

and a

    of str2, and false otherwise.

For example, isPrefixAndSuffix("aba", "ababa") is true because "aba" is a prefix of "ababa" and also a suffix, but isPrefixAndSuffix("abc", "abcd") is false.

Return an integer denoting the number of index pairs (i, j) such that i < j, and isPrefixAndSuffix(words[i], words[j]) is true.

 """
 
def countPrefixSuffixPairs(words):
    n = len(words)
    count = 0
    
    for i in range(n):
        for j in range(i + 1, n):
            if words[j].startswith(words[i]) and words[j].endswith(words[i]):
                count += 1
                
    return count


# Example usage
words = ["a", "ab", "aba", "ababa"]
print(countPrefixSuffixPairs(words))
# Pairs:
# (0, 2) → "a" is prefix & suffix of "aba"
# (0, 3) → "a" is prefix & suffix of "ababa"
# (2, 3) → "aba" is prefix & suffix of "ababa"
# Total = 3
 
 